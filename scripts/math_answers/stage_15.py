"""Answer checks of Stage 15, Differential equations."""

from __future__ import annotations

import cmath
import math

from . import close, page, rounds_to
from .stage_12 import _all
from .stage_14 import _area

S = "/math/differential-equations/"


# ----- 15.1 what a differential equation says -----


def _follow(rule, t, y, end, n=2000):
    """The path of y' = rule(t, y) from (t, y) to the time `end` (Runge-Kutta). y is a number or a list."""
    lone = not isinstance(y, (list, tuple))
    f = (lambda s, u: [rule(s, u[0])]) if lone else rule
    u, h = [y] if lone else list(y), (end - t) / n
    for _ in range(n):
        a = f(t, u)
        b = f(t + h / 2, [p + h / 2 * q for p, q in zip(u, a)])
        c = f(t + h / 2, [p + h / 2 * q for p, q in zip(u, b)])
        d = f(t + h, [p + h * q for p, q in zip(u, c)])
        u = [p + h / 6 * (q + 2 * r + 2 * s + w) for p, q, r, s, w in zip(u, a, b, c, d)]
        t += h
    return u[0] if lone else u


def _solves(rule, y, times, order=1):
    """Does the formula y(t) obey y' = rule(t, y) (or y'' = rule(t, y, y')) at all these times?"""
    h = 1e-3
    slope = lambda t: (y(t - 2 * h) - 8 * y(t - h) + 8 * y(t + h) - y(t + 2 * h)) / (12 * h)  # noqa: E731
    bend = lambda t: (-y(t - 2 * h) + 16 * y(t - h) - 30 * y(t) + 16 * y(t + h) - y(t + 2 * h)) / (12 * h * h)  # noqa: E731
    if order == 1:
        return all(close(slope(t), rule(t, y(t)), rel=1e-6, abs_=1e-6) for t in times)
    return all(close(bend(t), rule(t, y(t), slope(t)), rel=1e-5, abs_=1e-5) for t in times)


@page(S + "what-a-differential-equation-says/")
def _(a):
    pi, exp, ln = math.pi, math.exp, math.log
    H = lambda t: 8 + 2 * math.cos(pi * t / 6)  # noqa: E731
    share = lambda t: (pi / 3) * math.sin(pi * t / 6) / H(t)  # noqa: E731
    tide = lambda t, x: x * share(t)  # noqa: E731
    a("table", _all([(100 * share(t), s) for t, s in enumerate(("0", "5.4", "10.1", "13.1", "13.0", "8.4", "0"))]), says="| 14:00 | 10.1 % |")
    x, places = 6.0, []
    for r in (0, 0.054, 0.101, 0.131, 0.130, 0.084, 0):
        places.append((x, round(x * r + 1e-9, 3)))
        x = round(x + places[-1][1], 3)
    a("by the hour", [p for p, _ in places] == [6, 6, 6.324, 6.963, 7.875, 8.899, 9.647] and [w for _, w in places[:6]] == [0, 0.324, 0.639, 0.912, 1.024, 0.748], says="| 17:00 | 8.899 | 0.748 |")
    x = 6.0
    for k in range(12):
        x += 0.5 * x * share(k / 2)
    a("half hours", rounds_to(x, "9.84") and close(_follow(tide, 0, 6.0, 6), 10, abs_=1e-6), says="With half hours the same work gives 9.84")
    times = [0.7 * k for k in range(1, 16)]
    a("the story", _solves(tide, lambda t: 60 / H(t), times) and not _solves(tide, lambda t: 6 + 2 * t / 3, times) and not _solves(tide, lambda t: 60 / H(t) + 1, times) and close(6 + 2 / 3 * 6, 10), says="Try a third one: 60/H + 1.")
    a("the zone", _all([(5.5 / 0.6, "9.2"), (6.5 / 0.6, "10.8"), (1 / 0.6, "1.67"), (4 / 0.6, "6.7"), (9 / 0.6, "15")]), says="one has to search between 9.2 and 10.8")
    a("two rules", exp(-5) < 0.01 and rounds_to(0.001 * exp(7), "1.1") and close(_follow(lambda t, y: y - t, 0, 1.001, 7) - 8, 0.001 * exp(7), rel=1e-6) and close(_follow(lambda t, y: t - y, 0, 4.0, 5), 4 + 5 * exp(-5), rel=1e-9), says="An error of a thousandth has become 1.1 after 7 units.")
    logistic = lambda t, y: y * (3 - y)  # noqa: E731
    a("try it", close(_follow(logistic, 0, 0.14, 1.5) - _follow(logistic, 0, 0.04, 1.5), 0.8, abs_=0.01) and _follow(logistic, 0, 0.14, 6) - _follow(logistic, 0, 0.04, 6) < 1e-4, says="by the factor 8 in the first quarter of the time")
    a("three questions", _solves(lambda t, y: t - y, lambda t: t - 1 + 2 * exp(-t), times) and rounds_to(2 / math.e, "0.7358"), says="that gives 2/e = 0.7358")
    a("the machine", _all([(1e-6 * exp(7), "0.001"), (1e-6 * exp(14), "1")]) and close(sum(1 / math.factorial(k) for k in range(20)), math.e), says="With L = 1 a millionth may become a thousandth after 7 units")

    w = math.sqrt(9.81 / 3)
    chair = lambda c: lambda t, u: [u[1], -9.81 / c * u[0]]  # noqa: E731
    left = _follow(chair(2.6), 0, [0, 1.25], pi / w)
    rest = math.hypot(left[0], (left[1] + 1.25) / math.sqrt(9.81 / 2.6))
    a("ex1", _all([(w * w, "3.27"), (w, "1.808"), (2.5 / w, "1.38"), (pi / w, "1.74"), (1.25 / w, "0.69"), (rest, "0.15"), (2.5 / math.sqrt(9.81 / 2.6), "1.29"), (3 * math.sin(math.acos(1 - 2.5**2 / (6 * 9.81))), "1.35")]) and close(_follow(chair(3.0), 0, [0, 1.25], pi / w)[1], -1.25, abs_=1e-6), says="The same calculation gives a swing of 0.15 metres that is left over.")
    words = lambda t, n: 10 + 2 * t - n / 10  # noqa: E731
    known = lambda c: lambda t: 20 * t - 100 + c * exp(-t / 10)  # noqa: E731
    low = 10 * ln(3)
    a("ex2", all(_solves(words, known(c), times) for c in (0, 100, 600)) and _all([(known(100)(10), "137"), (known(100)(26), "427"), (low, "11.0"), (known(600)(low), "319.7"), (100 + 20 * low, "319.7"), (500 * exp(-2.6), "37"), (500 * exp(-5.2), "3")]) and 10 * 26 + 26**2 == 936 and known(100)(26) < 936 / 2 and words(0, 500) == -40, says="Learned were 10 · 26 + 26² = 936 words.")
    w = math.sqrt(9.81 / 4)
    other = (-1.1 - 0.8 * math.cos(w)) / math.sin(w)
    worst = max(math.hypot(p, (q - p * math.cos(w)) / math.sin(w)) for p in (0.75, 0.85) for q in (-1.15, -1.05))
    a("ex3", _all([(w, "1.566"), (2 * pi / w, "4.01"), (0.8 * math.cos(2 * w), "-0.79996"), (math.sin(2 * w), "0.0095"), ((-0.7 + 0.79996) / 0.0095, "10.5"), (0.8 * math.cos(w), "0.004"), (math.sin(w), "1.000"), (other, "-1.10"), (math.hypot(0.8, other), "1.36"), (worst, "1.43")]) and 0.01 / math.sin(2 * w) > 1, says="If each picture is wrong by 5 centimetres in the worst direction, it is 1.43.")

    circle = lambda t: math.sin(t)  # noqa: E731
    a(1, all(close(math.cos(t) ** 2 + circle(t) ** 2, 1) and close((-math.cos(t)) ** 2 + (-circle(t)) ** 2, 1) for t in times), says="(a) 1, linear, one. (b) 1, not linear, one. (c) 2, linear, two. (d) 3, not linear, three. (e) 1, not linear, one number and a sign.")
    plus = [0.1 * k for k in range(1, 30)]
    a(2, not any(_solves(lambda t, y: -y + 2, lambda t: 5 * exp(-t) + 3, [t]) for t in plus) and _solves(lambda t, y: 2 * math.sqrt(y), lambda t: t * t, plus) and not any(_solves(lambda t, y: 2 * math.sqrt(y), lambda t: t * t, [-t]) for t in plus) and _solves(lambda t, y, v: -9 * y, lambda t: math.sin(3 * t) + math.cos(3 * t), plus, 2) and _solves(lambda t, y: y * y, lambda t: 1 / (4 - t), plus) and _solves(lambda t, y: -y + exp(-t), lambda t: t * exp(-t), plus), says="(a) none, (b) t ≥ 0, (c) all, (d) all t below 4 for a story that starts at 0, (e) all.")
    two = lambda p, q: lambda t: p * exp(2 * t) + q * exp(-t)  # noqa: E731
    a(3, all(_solves(lambda t, y, v: v + 2 * y, two(p, q), plus, 2) for p, q in ((1, 2), (0, 3), (0.3, -1))) and 1 + 2 == 3 and 2 * 1 - 2 == 0 and rounds_to(ln(3e6) / 2, "7.5"), says="(b) A = 1, B = 2. (c) −3. (d) about 7.5. A story that is balanced so finely exists on paper, and no computer can follow it for long.")
    cubic = lambda t, y: y * (3 - y) * (y + 1)  # noqa: E731
    a(4, all(close(_follow(cubic, 0, s, 30, 6000), e, abs_=1e-6) for s, e in ((1.0, 3), (4.0, 3), (-0.5, -1), (-2.0, -1))), says="(a) −1, 0, 3. (b) To 3, to 3, to −1, to −1. (c) No. (d) No.")
    y, v = 1.0, 0.0
    for t in (0.0, 0.5):
        y, v = y + 0.5 * v, v + 0.5 * (t - 4 * y)
    a(5, (y, v) == (0, -3.75) and rounds_to(_follow(lambda t, u: [u[1], t - 4 * u[0]], 0, [1.0, 0.0], 1)[0], "-0.28"), says="y′ = v, v′ = t − 4y; after two steps y = 0, v = −3.75.")

    windy = lambda s: lambda t, x: x * share(t) - s  # noqa: E731
    a(6, _all([(_follow(windy(0), 6, 8.0, 0), "4.8"), (_follow(windy(0.3), 6, 8.0, 0), "6.24"), (_follow(windy(0.2), 6, 8.0, 0), "5.76"), (_follow(windy(0.4), 6, 8.0, 0), "6.72"), (62.4 / 6, "10.4"), (_follow(windy(0.3), 0, 6.24, 6), "8.0")]), says="(b) 4.8 km. (d) 6.24 km. (e) Between 5.8 and 6.7 km. The trick in (c) solves every linear equation of the order 1, and the next lesson is about it.")
    a(7, _all([(ln(7), "1.946"), (ln(7) / 0.3, "6.5"), (ln(7) / 0.1, "19.5"), (6 + (ln(7) - 0.6) / 0.3, "10.5"), (6 + (ln(7) - 1.8) / 0.1, "7.5"), (35 * exp(-1.5), "7.8"), (15 + 35 * exp(-1.5), "23"), (35 * exp(-0.6), "19.2"), (19.2 / 5, "3.84")]), says="(a) 6.5 and 19.5 months. (c) 10.5 and 7.5 months. (d) It depends on the season. (Real logs dry from the outside, thick ones more slowly. So split the wood, or use a moisture meter.)")
    k = ln(2) / 2
    a(8, _all([(k, "0.347"), (ln(8) / k, "6"), (ln(2) / k, "2"), (ln(10) / k, "6.6"), (ln(80) / k, "12.6")]) and 8 / 2**15 == 1 / 4096, says="(b) 6 days. (c) 2 days, 6.6 days. (d) By a factor of about 4,000. *If errors grow like this, better measurements add days, they do not multiply them.*")
    L, unit = 1.6, 400 * 1.6**4 / (384 * 3200)
    boards = [lambda x: x**4 - 2 * L * x**3 + L**3 * x, lambda x: x**2 * (L - x) ** 2, lambda x: x**4 - 4 * L * x**3 + 6 * L**2 * x**2]
    sags = [max(b(L * i / 200) for i in range(201)) * 16 / L**4 for b in boards]
    tip = lambda x: 12 * x * x - 24 * L * x + 12 * L * L  # noqa: E731
    a(9, _all([(unit, "0.00213"), (5000 * unit, "10.7"), (1000 * unit, "2.1"), (48000 * unit, "102")]) and all(close(s, e) for s, e in zip(sags, (5, 1, 48))) and close(tip(L), 0, abs_=1e-9), says="(a) four. (c) y = y′ = 0 at both ends. (d) y″ = y‴ = 0. (e) 11, 2 and 102 mm, so 5 to 1 to 48. *The law says nothing about the ends. Whoever takes the formula of the wrong bench is off by a factor of five or of ten.*")
    sink = lambda hole: lambda h: (120 - hole * math.sqrt(1962 * h)) / 1200  # noqa: E731
    a(10, _all([((120 / 0.8) ** 2 / 1962, "11.5"), ((120 / 0.6) ** 2 / 1962, "20.4"), (sink(0.6)(16), "0.0114"), (16 / sink(0.6)(0), "160"), (_area(lambda h: 1 / sink(0.6)(h), 0, 16), "524"), (math.sqrt(1962 * 16), "177.2")]) and close(16 / sink(0.6)(16), 1400, abs_=5), says="(a) Units, units, wrong sign. (b) No, it rests at 11.5 cm. (c) Yes. (d) Between 160 seconds and 23 minutes. So there is time to finish a phone call, but not a long one. In truth it is almost 9 minutes.")

    truth = lambda t: t - 1 + 2 * exp(-t)  # noqa: E731
    rounds = [lambda t: 1.0, lambda t: 1 - t + t * t / 2, lambda t: 1 - t + t * t - t**3 / 6, lambda t: 1 - t + t * t - t**3 / 3 + t**4 / 24]
    machine = all(close(1 + _area(lambda s, r=r: s - r(s), 0, t, 400), q(t), abs_=1e-5) for r, q in zip(rounds, rounds[1:]) for t in (0.5, 1.3))
    M = 1 - truth(0.5)
    first = lambda m, x: next(n for n in range(int(x) + 1, 99) if m * x**n / math.factorial(n) < 1e-6)  # noqa: E731
    a(11, machine and _all([(r(0.5), s) for r, s in zip(rounds[1:], ("0.6250", "0.7292", "0.7109"))] + [(truth(0.5), "0.7131"), (M, "0.287")] + [(abs(r(0.5) - truth(0.5)), s) for r, s in zip(rounds[1:], ("0.088", "0.016", "0.002"))]) and first(M, 0.5) == 7 and first(8, 10) == 39 and truth(10) - 1 <= 8.001, says="(b) 0.7109 against 0.7131. (c) L = 1, M = 0.287, seven rounds. (d) 39 rounds, or small pieces.")
    fish = lambda t, y: y * (2 - y) + math.sin(t) / 2  # noqa: E731
    paths = [_follow(fish, 0, s, 20) for s in (0.4, 1.0, 3.0)]
    a(12, close(2.3 * (2 - 2.3) + 0.5, -0.19) and close(1.7 * 0.3 - 0.5, 0.01) and close(0.3 * 1.7, 0.51) and rounds_to(ln(60) / 1.4, "2.9") and max(paths) - min(paths) < 1e-6 and all(1.7 < p < 2.3 for p in paths), says="(c) At least like $$e^{-1.4t}$$, below 0.01 after 2.9. (d) The start is forgotten. Everything was found by looking at the slopes at three heights.")
    root = lambda t, y: 3 * abs(y) ** (2 / 3)  # noqa: E731
    a(13, _solves(root, lambda t: t**3, plus) and _solves(root, lambda t: max(0.0, t - 1.05) ** 3, [0.5, 0.9, 1.3, 2, 2.5]) and _follow(root, 0, 0.0, 2) == 0 and rounds_to(_follow(root, 0, 1e-9, 2, 40000), "8.01"), says="(b) 0 up to a, then (t − a)³. (c) There is no L near 0. (d) 0 and 8.01.")

    odds = lambda t, x: exp(4 * t * x / (1 - t) ** 2)  # noqa: E731
    goal = lambda t, x: 2 * (odds(t, x) - 1) / (odds(t, x) + 1)  # noqa: E731
    speed = lambda t, x: (goal(t, x) - x) / (1 - t)  # noqa: E731
    bend = lambda t: (4 * t / (1 - t) ** 2 - 1) / (1 - t)  # noqa: E731
    half = 0.5 + 0.5 * speed(0, 0.5)
    a("paper", _all([(odds(0.5, 0.5), "54.6"), (goal(0.5, 0.5), "1.93"), (speed(0.5, 0.5), "2.86"), (half, "0.25"), (odds(0.5, half), "7.39"), (goal(0.5, half), "1.52"), (speed(0.5, half), "2.55"), (half + 0.5 * speed(0.5, half), "1.52"), (bend(0), "-1"), (bend(0.5), "14")]) and close(bend(0.9), 3600, rel=0.01) and close((speed(0.5, 1e-5) - speed(0.5, -1e-5)) / 2e-5, 14, rel=1e-4), says="At t = 0.5 it is 14, and at t = 0.9 about 3,600.")


# ----- 15.2 first-order linear equations -----


@page(S + "first-order-linear-equations/")
def _(a):
    pi, exp, ln = math.pi, math.exp, math.log
    times = [0.3 * k for k in range(1, 16)]

    def dew(warm, share):
        """Dew point after Magnus, for air of this temperature and relative humidity."""
        g = ln(share) + 17.62 * warm / (243.12 + warm)
        return 243.12 * g / (17.62 - g)

    church = lambda t: 16 - 10 * exp(-t / 10)  # noqa: E731
    a("wall", _solves(lambda t, y: (16 - y) / 10, church, times) and _all([(church(5), "9.9"), (10 * ln(1 / 0.44), "8.2"), (exp(-0.5), "0.607")]) and 11 < dew(16, 0.75) < 12 and church(9) > 11.6 > church(8), says="After nine mild days the doors may be opened.")
    a("weights", _all([(100 * (1 - exp(-0.5)), "39"), (100 * (exp(-0.5) - exp(-1)), "24"), (100 * exp(-1), "37"), (0.393 * 16 + 0.239 * 10 + 0.368 * 6, "10.9"), (16 * (1 - exp(-0.5)) + 10 * (exp(-0.5) - exp(-1)) + 6 * exp(-1), "10.9")]) and exp(-3) < 0.05, says="0.393\\cdot16 + 0.239\\cdot10 + 0.368\\cdot6 = 10.9")
    a("standard", all(_solves(lambda t, y: 4 * t - 2 * y / t, lambda t, c=c: t * t + c / t**2, [1 + s for s in times]) for c in (0, 1, -3)), says="It fits for every C.")
    a("spring", _solves(lambda t, y: (6 + 0.3 * t - y) / 10, lambda t: 3 + 0.3 * t, times), says="If something changes evenly, the time constant is the delay itself.")
    waves = []
    for period in (1, 8, 365):
        w = 2 * pi / period
        waves.append((10 * w, 1 / math.hypot(1, 10 * w), math.atan(10 * w) / w))
    a("waves", _all([(waves[0][0], "63"), (waves[0][1], "0.016"), (24 * waves[0][2], "6"), (waves[1][0], "7.9"), (waves[1][1], "0.13"), (waves[1][2], "1.8"), (waves[2][0], "0.17"), (waves[2][1], "0.99"), (waves[2][2], "9.9"), (6 * waves[0][1], "0.1")]), says="Inside this is 6 · 0.016 = 0.1 degree")

    first = lambda t: 0.1 + 1960 / (20 + t) ** 2  # noqa: E731
    a("ex1", _solves(lambda t, s: 0.2 - s / (20 + t), lambda t: first(t) * (20 + t), times) and _all([(first(20), "1.33"), (20 * ln(1.225 / 0.9), "6.2"), (0.1 + 4.9 * 20 / 40, "2.55"), (math.sqrt(490 / 0.9) - 10, "13.3"), (0.1 + 490 / 900, "0.64"), (0.9 / 1.225, "0.735")]) and close(first(0), 5) and close(first(20) - 0.1, 1.225), says="It is good after 13.3 days, in half the time")
    fund = lambda start: lambda t: 500 * exp(0.02 * t) + (start - 500) * exp(0.04 * t)  # noqa: E731
    a("ex2", all(_solves(lambda t, w: 0.04 * w - 10 * exp(0.02 * t), fund(s), times) for s in (300, 540)) and _all([(50 * ln(25), "161"), (50 * ln(5), "80"), (50 * ln(2.5), "46"), (fund(400)(40), "617"), (500 * 2.2255 - 100 * 4.953, "617"), (exp(2), "7.4")]) and close(_area(lambda s: 10 * exp(-0.02 * s), 0, 1500), 500, rel=1e-6) and max(range(80), key=lambda k: fund(400)(k)) == 46, says="It keeps growing until year 46, and it is empty at year 80.")
    pond = lambda t: 2 * t * exp(-0.05 * t)  # noqa: E731
    a("ex3", _solves(lambda t, p: 2 * exp(-0.05 * t) - 0.05 * p, pond, times) and rounds_to(pond(20), "14.7") and rounds_to(2 / 0.001 * (exp(-1) - exp(-1.02)), "14.6") and max(range(100), key=pond) == 20, says="With k = 0.051 the old formula gives 14.6 kilograms on day 20")

    m = 1e-5
    rate = lambda f, t: (f(t + m) - f(t - m)) / (2 * m)  # noqa: E731
    mus = [(lambda t: exp(-3 * t), lambda t: -3), (lambda t: 1 / t, lambda t: -1 / t), (lambda t: exp(math.sin(t)), math.cos), (lambda t: 1 + t * t, lambda t: 2 * t / (1 + t * t))]
    a(1, all(close(rate(mu, t), p(t) * mu(t), rel=1e-6, abs_=1e-8) for mu, p in mus for t in times), says="(a) $$e^{-3t}$$. (b) 1/t. (c) $$e^{\\sin t}$$. (d) None, it is not linear. (e) 1 + t², but nothing has to be done.")
    a(2, _solves(lambda t, y: 6 - 2 * y, lambda t: 3 - 3 * exp(-2 * t), times) and _solves(lambda t, y: exp(-t) - y, lambda t: (t + 2) * exp(-t), times) and _solves(lambda t, y: (t**3 + y) / t, lambda t: t**3 / 2 + t / 2, times) and _solves(lambda t, y: 2 * t * (1 - y), lambda t: 1 + 2 * exp(-t * t), times), says="(a) 3 − 3$$e^{-2t}$$. (b) (t + 2)$$e^{-t}$$. (c) t³/2 + t/2. (d) 1 + 2$$e^{-t^2}$$.")
    a(3, _solves(lambda t, y: 6 * t + 5 - 3 * y, lambda t: 2 * t + 1, times) and _solves(lambda t, y: 10 * exp(2 * t) - 3 * y, lambda t: 2 * exp(2 * t), times) and _solves(lambda t, y: 10 * math.cos(t) - 3 * y, lambda t: 3 * math.cos(t) + math.sin(t), times) and close(10 / 3 / math.sqrt(1 + 1 / 9), math.sqrt(10)), says="(a) 2t + 1. (b) 2$$e^{2t}$$. (c) 3 cos t + sin t. (d) The sum of (a) and (c). (e) For multiples of $$e^{-3t}$$.")
    ten = 12 - 10 * exp(-1)
    a(4, _all([(ten, "8.3"), (0.632 * 12 + 0.368 * 2, "8.3"), ((ten + 8) * exp(-0.2) - 8, "5.4"), (12 * exp(-0.7), "5.96"), ((-8 - ten) / 10, "-1.63"), (ten - 2 * 1.63, "5.1")]) and 12 * exp(-0.7) > 5, says="(a) 8.3 °C. (b) 5.4 °C. (c) The warm day a week earlier.")
    a(5, _all([(1 - exp(-1), "0.63"), (1 - exp(-3), "0.95"), (100 * exp(-5), "0.7"), (math.atan(10), "1.471"), (math.atan(20), "1.521"), (1 / math.hypot(1, 10), "0.0995"), (1 / math.hypot(1, 20), "0.0499")]), says="(a) False. (b) True. (c) True. (d) False. (e) True, up to a difference that fades.")

    def smooth(keep, values, start):
        out = [start]
        for v in values:
            out.append(keep * out[-1] + (1 - keep) * v)
        return out

    alarm = lambda keep: next(k for k, v in enumerate(smooth(keep, [600] * 60, 100)) if v >= 500)  # noqa: E731
    ramp = smooth(0.9, [5 * k for k in range(1, 400)], 0)
    a(6, alarm(0.9) == 16 and alarm(0.5) == 3 and close(5 * 399 - ramp[-1], 45, abs_=1e-6) and _all([(-1 / ln(0.9), "9.5"), (5 * -1 / ln(0.9), "47"), (30 * math.sqrt(0.1 / 1.9), "6.9"), (math.sqrt(0.01 / 0.19), "0.229"), (30 * math.sqrt(0.25 / 0.75), "17")]), says="(a) 9.5 s. (b) In second 16. (c) 45 ms. (d) About 6.9 ms. (e) Alarm in second 3, scatter 17 ms.")
    low = 16.0
    for _ in range(40):
        high = 60 - (60 - low) * exp(-0.2)
        low = high * exp(-0.4)
    day = lambda t: 60 - (60 - low) * exp(-t / 40) if t < 8 else high * exp(-(t - 8) / 40)  # noqa: E731
    a(7, _all([(high, "24.1"), (low, "16.2")]) and close((_area(day, 0, 8) + _area(day, 8, 24)) / 24, 20, abs_=1e-3), says="(a) 24.1 and 16.2 °C. (b) 20 °C. (c) No, warmest at 8 in the evening. (d) No, the same.")
    bog = lambda t: 5 * (1 - exp(-t / 10000))  # noqa: E731
    a(8, rounds_to(bog(5000), "1.97") and round(bog(5000) / 0.0005, -2) == 3900 and round(10000 * ln(1.25), -1) == 2230 and round(10000 * ln(5), -3) == 16000 and rounds_to(bog(9000), "2.97"), says="(a) h′ = 0.0005 − h/10,000, at most 5 m. (b) 1.97 m, one would say 3,900 years. (c) About 2,230 years. (d) The numbers of the law do not hold there.")
    w = 2 * pi / 24
    a(9, _all([(8 / math.hypot(1, 6 * w), "4.3"), (math.atan(6 * w) / w, "3.8"), (math.sqrt(3) / w, "6.6"), (2 * pi * 6 / 8766, "0.0043")]) and close(math.atan(math.sqrt(3)) / w, 4) and pi / 2 / w < 10, says="(a) 4.3 degrees, warmest at about 18:50. (b) τ = 6.6 h, warmest at 19:00. (c) No, it is more than 6 hours late. (d) Whole, and 6 hours late.")
    a(10, close(0.02 * 4 / 2, 0.2**2) and _all([(2 * ln(10), "4.6"), (math.sqrt(0.02 * 60), "1.1"), (math.sqrt(0.02), "0.14")]) and close(_follow(lambda t, v: 0.02 - 2 * v / 4, 0, 0.0, 2 * ln(10)), 0.036, rel=1e-6), says="(a) V′ = s² − 2V/τ. (b) 0.2 m. (c) After 4.6 s. (d) 1.1 m. (e) σ = 0.14 m.")
    a(11, close(_area(lambda t: 10 * exp(-t / 10), 0, 400), 100, rel=1e-6) and _all([(high - low, "7.95"), (40 * (high - low), "318"), (60 - 318 / 8, "20.25"), (318 / 16, "19.875")]), says="(a) It is τ(T(P) − T(0)). (b) The difference of the means is at most τD/P. (c) 100 degree-days. (d) Because T(P) = T(0).")
    u = lambda t: 1 + math.sqrt(2) / 4 * math.cos(t - pi / 4)  # noqa: E731
    a(12, _solves(lambda t, y: y * (1 - y * (1 + math.cos(t) / 2)), lambda t: 1 / u(t), times) and _all([(1 / u(pi / 4), "0.739"), (1 / u(5 * pi / 4), "1.547"), (1 / 1.5, "0.667"), (1 / 0.5, "2")]), says="(a) u′ = −u + 1/K. (b) 1/y follows 1/K with time constant 1. (c) 1 + (√2/4) cos(t − π/4). (d) y between 0.739 and 1.547, K between 0.667 and 2.")
    good = _area(lambda s: exp(-s) / (1 + s), 0, 45)
    back = _follow(lambda t, y: y - 1 / (1 + t), 20, 0.0, 0)
    a(13, rounds_to(good, "0.596347") and rounds_to(ln(1 / (good - 0.5963)), "10") and close(back, good, abs_=1e-6) and exp(-20) / 21 < 1e-10, says="(a) See above. (b) The integral of $$e^{-s}$$/(1 + s) from 0 to ∞. (c) At about t = 10. (d) Start at a late time with any guess, and go backwards.")

    block = 0.72 * 0.64 * 3.45
    tau = 45 * block
    a("the copper", _all([(block, "1.59"), (16 / block, "10.1"), (tau, "71.5"), (tau * ln(16 / 15), "4.6"), (45 * 1.59 / 16, "4.5"), (45 * exp(-1), "16.6"), (45 * exp(-3), "2.2"), (45 * 1.59, "72"), (0.72 * 0.64 * 8.96, "4")]), says="= 4.6 seconds. In this short time almost nothing leaves the phone.")
    a("the wax", _all([(0.15 * 100, "15"), (35 / 45, "0.78"), (15 / 0.78, "19")]), says="For its 15 joules it needs 15/0.78 = 19 seconds")


# ----- 15.3 second-order linear equations -----


def _roots(c, k):
    """The two roots of r^2 + c r + k, the one nearer to the right first."""
    w = cmath.sqrt(c * c / 4 - k)
    return -c / 2 + w, -c / 2 - w


def _free(c, k, y, v):
    """The motion of y'' + c y' + k y = 0 that starts at y with the speed v, and its speed."""
    r, s = _roots(c, k)
    if abs(r - s) < 1e-9:
        b = v - r * y
        return lambda t: ((y + b * t) * cmath.exp(r * t)).real, lambda t: ((b + r * (y + b * t)) * cmath.exp(r * t)).real
    p = (v - s * y) / (r - s)
    q = y - p
    return lambda t: (p * cmath.exp(r * t) + q * cmath.exp(s * t)).real, lambda t: (p * r * cmath.exp(r * t) + q * s * cmath.exp(s * t)).real


def _first(fn, end, level=0.0, n=6000):
    """The first time at which fn falls to the level (None if it does not until `end`)."""
    for k in range(1, n + 1):
        if fn(end * k / n) <= level:
            lo, hi = end * (k - 1) / n, end * k / n
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if fn(mid) <= level else (mid, hi)
            return hi
    return None


@page(S + "second-order-linear-equations/")
def _(a):
    pi, exp, ln, root = math.pi, math.exp, math.log, math.sqrt
    times = [0.3 * k for k in range(1, 14)]
    law = lambda c, k, more=0: lambda t, y, v: more - k * y - c * v  # noqa: E731

    door = lambda t: 120 * exp(-0.5 * t) - 30 * exp(-2 * t)  # noqa: E731
    a("creeping", _solves(law(2.5, 1), door, times, 2) and close(door(0), 90) and rounds_to(2 * ln(120), "9.6") and rounds_to(_first(_free(2.5, 1, 90, 0)[0], 40, 1), "9.6") and rounds_to(_first(_free(10 / 3, 1, 90, 0)[0], 40, 1), "14"), says="Down to 1 degree it takes until")
    swing = lambda t: exp(-0.6 * t) * (90 * math.cos(0.8 * t) + 67.5 * math.sin(0.8 * t))  # noqa: E731
    fn, speed = _free(1.2, 1, 90, 0)
    hit = _first(fn, 6)
    a("swinging", _solves(law(1.2, 1), swing, times, 2) and all(close(swing(t), fn(t), abs_=1e-9) for t in times) and _all([(hit, "2.77"), (0.8 * hit, "2.214"), (-speed(hit), "17")]) and close(math.tan(0.8 * hit), -4 / 3, rel=1e-6) and rounds_to(-_free(0, 1, 90, 0)[1](pi / 2), "90"), says="It is 17 degrees a second.")
    a("double", _solves(law(2, 1), lambda t: 90 * (1 + t) * exp(-t), times, 2) and _first(lambda t: 90 * (1 + t) * exp(-t), 60) is None, says="For the door A = 90 and B = 90.")
    a("circle", all(close(abs(z), 1) for c in (0, 0.5, 1.2, 1.9) for z in _roots(c, 1)) and all(close(abs(_roots(c, 1)[0] * _roots(c, 1)[1]), 1) for c in (2.5, 4)), says="So they stay *on a circle*.")
    late = lambda c: max(0.01 * k for k in range(4000) if abs(_free(c, 1, 1, 0)[0](0.01 * k)) > 0.02)  # noqa: E731
    small = lambda c: max(0.01 * k for k in range(4000) if abs(_free(c, 1, 1, 0)[0](0.01 * k)) > 1e-6)  # noqa: E731
    a("try it", _all([(late(1.2), "5.9"), (late(1.6), "3.8"), (late(2), "5.8")]) and small(2) < small(1.6), says="It is 5.9 at 1.2, it jumps down to 3.8 at 1.6")
    signs = [0.37 * j - 2.9 for j in range(17)]
    a("quarter", all((max(z.real for z in _roots(c, k)) < 0) == (c > 0 and k > 0) for c in signs for k in signs), says="Both roots lie on the left side exactly if c > 0 and k > 0.")

    p, b = ln(0.8) / 2.5, 2 * pi / 2.5
    c, k = -2 * p, p * p + b * b
    more = _roots(1.785, k)[0]
    a("ex1", _all([(ln(12) / ln(1.25), "11.1"), (ln(12) / -p, "28"), (p, "-0.0893"), (b, "2.513"), (c, "0.1785"), (k, "6.32"), (2 * root(k), "5.03"), (100 * c / (2 * root(k)), "3.5"), (more.imag, "2.35"), (ln(12) / 0.893, "2.8"), (2 * pi / 2.35, "2.67")]), says="*Ten times the friction, a tenth of the waiting.*")
    rows = []
    for c in (0, 1.6, 4):
        fn, speed = _free(c, 4, 0, 1.5)
        grid = [0.0005 * j for j in range(8000)]
        away = _first(fn, 4)
        inside = [t for t in grid if away is None or t <= away]
        rows.append((100 * max(map(fn, inside)), max(abs(4 * fn(t) + c * speed(t)) for t in inside), 0 if away is None else -speed(away)))
    a("ex2", _all([(rows[0][0], "75"), (rows[1][0], "45"), (rows[2][0], "28"), (rows[0][1], "3.0"), (rows[1][1], "2.6"), (rows[2][1], "6.0"), (rows[0][2], "1.5"), (rows[1][2], "0.4"), (root(3.36), "1.833"), (1.5 / 1.833, "0.818"), (0.818 * 0.603 * 0.916, "0.452")]) and rows[2][2] < 1e-3, says="| 1.6 | 45 cm | 2.6 | 0.4 m/s |")
    fn, speed = _free(2, 1, 90, -200)
    hit = _first(fn, 5)
    need = 200 / 90
    a("ex3", _all([(hit, "0.82"), (-speed(hit), "48.5"), (need, "2.22"), (1 / need, "0.45"), (need + 1 / need, "2.67"), (_first(_free(need + 1 / need, 1, 90, 0)[0], 60, 1), "10.5")]) and _first(_free(2, 1, 90, -89)[0], 40) is None and _first(_free(2.68, 1, 90, -200)[0], 40) is None and _first(_free(2.6, 1, 90, -200)[0], 40) is not None, says="= −48.5 degrees a second.")

    a(1, [tuple(round(z.real, 6) + 1j * round(z.imag, 6) for z in _roots(c, k)) for c, k in ((5, 6), (6, 9), (4, 13), (-1, -2), (0, 16), (3, 0))] == [(-2, -3), (-3, -3), (-2 + 3j, -2 - 3j), (2, -1), (4j, -4j), (0, -3)], says="(a) −2, −3: creeps back. (b) −3 twice: creeps back. (c) −2 ± 3i: swings and fades. (d) 2, −1: runs away. (e) ±4i: swings for ever. (f) 0, −3: comes to rest somewhere.")
    a(2, _solves(law(5, 6), lambda t: 3 * exp(-2 * t) - 2 * exp(-3 * t), times, 2) and _solves(law(6, 9), lambda t: (2 + 6 * t) * exp(-3 * t), times, 2) and _solves(law(4, 13), lambda t: 2 * exp(-2 * t) * math.sin(3 * t), times, 2), says="(a) 3$$e^{-2t}$$ − 2$$e^{-3t}$$. (b) (2 + 6t)$$e^{-3t}$$. (c) 2$$e^{-2t}$$ sin 3t.")
    a(3, _solves(law(5, 4), lambda t: exp(-t) + exp(-4 * t), times, 2) and _solves(law(-4, 4), lambda t: t * exp(2 * t), times, 2) and _solves(law(2, 26), lambda t: exp(-t) * math.cos(5 * t), times, 2) and _solves(law(2, 0), lambda t: 3 + exp(-2 * t), times, 2), says="(a) y″ + 5y′ + 4y = 0. (b) y″ − 4y′ + 4y = 0. (c) y″ + 2y′ + 26y = 0. (d) y″ + 2y′ = 0. (e) Three roots are needed, so the order is at least three.")
    a(4, _all([(2 * pi / root(4 - 0.04), "3.16"), (exp(-0.2 * 3.16), "0.53")]) and _free(0, -1, 1, -1.01)[0](9) < 0 < _free(0, -1, 1, -0.99)[0](9), says="(a) B. (b) A. (c) C. (d) D. (e) Yes, with a speed below −1.")
    a(5, _solves(law(1, 3, 5), lambda t: 5 / 3 + exp(-t / 2) * math.cos(root(2.75) * t), times, 2) and not _solves(law(1, 3, 5), lambda t: 10 / 3 + exp(-t / 2) * math.cos(root(2.75) * t), times, 2), says="(a) True. (b) False. (c) True, nearly. (d) True. (e) False. (f) True.")

    def sugar(last):
        p, q = (13 * 48 - 80 * last) / 1264, (48 * last - 13 * 13) / 1264
        z = p / 2 + cmath.sqrt(p * p / 4 + q)
        return p, q, cmath.log(z) / 0.5

    p, q, r = sugar(-5)
    a(6, 48 * 48 - 80 * 13 == 1264 and _all([(p, "0.810"), (q, "-0.324"), (r.real, "-1.13"), (r.imag, "1.56"), (-2 * r.real, "2.26"), (abs(r) ** 2, "3.7"), (0.810 * -5 - 0.324 * 13, "-8.3"), (0.810 * -8.3 + 0.324 * 5, "-5.1"), (sugar(0)[2].real, "-2.0"), (sugar(0)[2].imag, "1.66"), (sugar(-10)[2].real, "-0.67"), (sugar(-10)[2].imag, "1.33"), (100 * 2.26 / (2 * root(3.7)), "59")]), says="(a) p = x + z, q = −xz with x = $$e^{rh}$$, z = $$e^{sh}$$. (b) p = 0.810, q = −0.324. (c) −1.13 ± 1.56i per hour, c = 2.26, k = 3.7. (d) −8.3 and −5.1. (e) b changes little, a by a factor of three.")
    a(7, _all([(root(40 / 1.125), "6.0"), ((11 / 6) ** 2, "3.4")]), says="(a) T″ = (4H/(λd)) T. (b) m = √(4H/(λd)). (c) 3.4 times. (d) Thin. (e) There is a condition at each end, not two at the start.")
    a(8, _all([(9.81 * 9 / (4 * pi**2), "2.24"), (9.81 * 4 / (4 * pi**2), "0.99")]), says="(a) y″ = −(g/L) y. (b) 2.24 m. (c) No. (d) No, 0.99 m. (e) Friction and water carried along; L is a little smaller.")
    a(9, _all([(2 * pi / 0.5, "12.6"), (100 / 3.6 * 4, "111"), (100 / 3.6 * 3, "83"), (ln(2) / 0.0625, "11")]) and close(0.25 * (1 - 1.5), -0.125) and close(0.25 * 3 / 1, 0.75), says="(a) It weaves for ever, 12.6 s per swing. (b) It is the friction; critical at τ = 4 s. (c) 111 m; 3 s give 75 per cent of critical, which is good. (d) c = −0.125, the weaving grows. (e) 11 s.")
    w = root(9.81 * 1.5 / 1.6)
    a(10, _all([(0.8 / 1.5, "0.533"), (w * w, "9.20"), (math.acosh(1.0667 / 0.02) / w, "1.54"), (ln(2) / w, "0.23"), (1.0667 / 0.02, "53.3")]), says="(a) x″ = g(1.5x − 0.8)/1.6. (b) x = 0.533 m; y″ = 9.20y. (c) After 1.54 s. (d) 0.23 s. (e) The harder hold at rest.")
    fn, speed = _free(0.179, 6.32, 1, 0)
    energy = lambda t: speed(t) ** 2 / 2 + 6.32 * fn(t) ** 2 / 2  # noqa: E731
    a(11, rounds_to(exp(-0.179 * 2.5), "0.64") and close((energy(1 + 1e-5) - energy(1 - 1e-5)) / 2e-5, -0.179 * speed(1) ** 2, rel=1e-5) and close(energy(25) / energy(0), exp(-0.179 * 25), rel=0.05), says="(a) Differentiate and put the law in. (b) E starts at 0 and can only fall. (c) Like $$e^{-ct}$$, and the size like $$e^{-ct/2}$$. (d) 36 per cent.")

    def best(share):
        ratio = ln(1 / share) / pi
        return 2 * ratio / math.hypot(1, ratio)

    fn, speed = _free(best(0.02), 1, 1, 0)
    low = pi / root(1 - best(0.02) ** 2 / 4)
    a(12, _all([(best(0.02), "1.56"), (best(0.001), "1.82"), (low, "5.02"), (_first(fn, 5, 0.02), "3.60"), (_first(_free(2, 1, 1, 0)[0], 20, 0.02), "5.83")]) and close(fn(low), -0.02, rel=1e-6) and close(speed(low), 0, abs_=1e-9) and late(1.5) > 5, says="(a) At t = π/b, with the depth $$e^{a\\pi/b}$$. (b) c = 1.56. (c) Because the lowest point leaves the band. (d) Towards the critical value, c = 1.82.")
    cost = [0.0, 0.0, 0.0]
    for n in range(3, 300):
        cost.append(n + 1 + 12 / (n * (n - 1) * (n - 2)) * sum((k - 1) * (n - k) * cost[k - 1] for k in range(1, n + 1)))
    tops = (cost[299] / 300 - cost[149] / 150) / ln(300 / 150)
    a(13, 2 * 7 * 12 == 24 * 7 and close(tops, 12 / 7, rel=0.01) and all((r + 1) * (r + 2) - 12 == 0 for r in (2, -5)), says="(a) By the chain rule. (b) Both give the factor r(r + 1)(r + 2). (c) D(D − 2)(D + 5)F = 24$$e^{2s}$$; 0, 2, −5. (d) (12/7) s$$e^{2s}$$. (e) (12/7) n ln n.")

    ramp = lambda t: 1 - t * t / 8  # noqa: E731
    a("the ramp", _solves(lambda t, x, v: -3 / t * v - 1, ramp, times, 2) and _all([(1.5 / 0.2, "7.5"), (1.5 / 0.1, "15"), (3.83 / 0.2, "19"), (3.83 / 0.1, "38"), (root(0.001), "0.0316")]), says="So after 15 and 30 steps.")
    wave = lambda u: _area(lambda s: math.cos(s - u * math.sin(s)), 0, pi, 400) / pi  # noqa: E731
    zeros = []
    for lo, hi in ((3, 5), (6, 8), (9, 11)):
        for _ in range(50):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (wave(lo) > 0) == (wave(mid) > 0) else (lo, mid)
        zeros.append(lo)
    a("the zeros", _all([(zeros[0], "3.832"), (zeros[1], "7.016"), (zeros[2], "10.173"), (zeros[1] - zeros[0], "3.184"), (zeros[2] - zeros[1], "3.158")]) and zeros[1] - zeros[2] < 0, says="with the distances 3.832, 3.184 and 3.158")
    x, y, highs = [1.0, 1.0], [1.0, 1.0], []
    for n in range(1, 301):
        new = [v - m * v for v, m in zip(y, (0.04, 0.01))]
        y = [u + (n - 1) / (n + 2) * (u - v) for u, v in zip(new, x)]
        x = new
        highs.append(0.02 * x[0] ** 2 + 0.005 * x[1] ** 2)
    limit = max(sum(m / 2 * (2 * wave(root(m) * t) / (root(m) * t)) ** 2 for m in (0.04, 0.01)) for t in range(260, 291))
    a("the limit", _all([(exp(0.01 * 277), "16"), (limit / max(highs[259:290]), "21")]), says="gives twenty-one times")


# ----- 15.4 forced and damped oscillators -----


def _gain(r, quality):
    """How many times the slow height a push with the pace r (own pace 1) brings."""
    return 1 / math.hypot(1 - r * r, r / quality)


def _through(r, quality):
    """The same for shaking ground."""
    return math.hypot(1, r / quality) * _gain(r, quality)


def _late(r, quality):
    """The delay in degrees, between 0 and 180."""
    return math.degrees(math.atan2(r / quality, 1 - r * r))


def _pushed(c, k, force, end, n=20000):
    """The height at the time `end` of y'' + c y' + k y = force(t), from rest."""
    return _follow(lambda t, u: [u[1], force(t) - c * u[1] - k * u[0]], 0, [0.0, 0.0], end, n)[0]


@page(S + "forced-and-damped-oscillators/")
def _(a):
    pi, exp, ln, root, cos, sin = math.pi, math.exp, math.log, math.sqrt, math.cos, math.sin
    times = [0.3 * k for k in range(1, 14)]
    push = lambda c, k, force: lambda t, y, v: force(t) - k * y - c * v  # noqa: E731

    c = 2 * 1.8 * ln(1 / 0.9)
    k = (2 * pi * 1.8) ** 2 + (c / 2) ** 2
    w = root(k)
    a("bucket", _all([(c, "0.379"), (k, "128"), (w, "11.3"), (0.2 * 128, "25.6"), (25.6 / (0.379 * 11.3), "6.0"), (w / c, "30"), (pi / ln(1 / 0.9), "30"), (pi / ln(2), "4.5"), (0.2 * pi / ln(2), "0.9")]), says="and together this is nearly")
    rows = [(0.9, "0.5", "1.3", "2.7"), (1.5, "0.83", "3.3", "6.5"), (1.7, "0.94", "8.9", "18"), (1.8, "1", "30", "60"), (1.9, "1.06", "8.4", "17"), (2.1, "1.17", "2.8", "5.5"), (3.6, "2", "0.33", "0.7")]
    a("paces", all(_all([(s / 1.8, r), (_gain(s / 1.8, 29.82), g), (2 * _gain(s / 1.8, 29.82), h)]) for s, r, g, h in rows), says="| 1.7 | 0.94 | 8.9 | 18 mm |")
    top = 0.2 * 29.82
    a("build-up", all(_all([(1 - 0.9**n, x), (top * (1 - 0.9**n), h)]) for n, x, h in ((5, "0.41", "2.4"), (10, "0.65", "3.9"), (15, "0.79", "4.7"), (30, "0.96", "5.7"))) and rounds_to(2 * pi, "6") and close(1 - exp(-pi / 3), 2 / 3, abs_=0.02) and rounds_to(1 - exp(-pi), "0.96"), says="| 15 | 0.79 | 4.7 cm |")
    near = _pushed(c, k, lambda t: 0.2 * k * cos(w * t), 10.25 / 1.8)
    a("build-up by the law", close(near, top * (1 - 0.9**10.25), rel=0.01), says="There are Kim's ten steps.")
    a("factor t", _solves(push(0, 9, lambda t: 5 * cos(3 * t)), lambda t: 5 / 6 * t * sin(3 * t), times, 2), says="Here it is again:")
    a("nearly in step", _solves(push(0, 1, lambda t: 2 * cos(0.95 * t)), lambda t: 2 * (cos(0.95 * t) - cos(t)) / (1 - 0.95**2), times, 2) and all(close(cos(0.95 * t) - cos(t), 2 * sin(0.025 * t) * sin(0.975 * t), abs_=1e-12) for t in times), says="a difference of two cosines became a product")
    a("ground", all(close(_through(root(2), q), 1) for q in (0.5, 1, 3, 10, 100)) and all(_through(r, 1) > _through(r, 10) for r in (1.5, 2, 5)) and all(_through(r, 1) < _through(r, 10) for r in (0.5, 1, 1.3)) and _solves(lambda t, y, v: -4 * (y - cos(3 * t)) - 0.5 * (v + 3 * sin(3 * t)), lambda t: ((4 + 1.5j) / (4 - 9 + 1.5j) * cmath.exp(3j * t)).real, times, 2), says="and *for every Q*")
    p = lambda z: z * z + 0.7 * z + 5  # noqa: E731
    r, s = _roots(0.7, 5)
    a("plane", all(close(abs(p(1j * x)), abs(1j * x - r) * abs(1j * x - s)) for x in (0.5, 2, 2.236, 4)) and _all([(11.31 / 4.53 / 2, "1.25")]), says="The length of a product is the product of the lengths.")

    d = ln(2) / 0.5
    q = 2 * pi * 660 / (2 * d)
    off = root(1e-6 - 1 / 1500**2)
    a("ex1", _all([(d, "1.386"), (2 * d, "2.77"), (2 * pi * 660, "4147"), (ln(3) / d, "0.79"), (off, "0.000745"), (off / 2, "0.00037"), (660 * off / 2, "0.25"), (660 * (2 ** (1 / 12) - 1), "39"), (root(4e-6 - 1 / 1500**2) / 2, "0.0009"), (660 * root(4e-6 - 1 / 1500**2) / 2, "0.6")]) and abs(q - 1500) < 6 and _gain(1 + 0.24 / 660, q) > 1000 > _gain(1 + 0.26 / 660, q) and rounds_to(2 * pi * 660 * 0.02 / (2 * ln(2)), "60") and close(_gain(662 / 660, q) / 1000, 1 / 6, abs_=0.01), says="The voice must be right to *a quarter of a vibration in 660*")
    a("ex2", _all([(root(11), "3.32"), (15 / root(11), "4.5"), ((2 * pi * 4.52) ** 2, "807"), (9.81 / 807, "0.012"), (_through(3.32, 5), "0.120"), (0.03 * _through(3.32, 5), "0.0036"), (_through(5, 5), "0.059"), (0.03 * _through(5, 5), "0.0018"), (9810 / (6 * pi) ** 2, "28"), (_through(3.32, 1), "0.33"), (0.03 * _through(3.32, 1), "0.01"), (exp(-pi / 5), "0.53"), (100 * exp(-pi), "4")]) and close(root(2 / 577), _through(5, 5), rel=1e-3), says="These springs sink by 28 millimetres.")
    a("ex3", _all([(1.9 / 2, "0.95"), (1 / 0.014, "71"), (1 / 0.4, "2.5"), (_gain(2, 71), "0.33")]), says="moves it by 7 centimetres.")

    a(1, all(close(f * _gain(x / root(k), root(k) / c) / k, size) and rounds_to(_late(x / root(k), root(k) / c), turn) for c, k, x, f, size, turn in ((4, 4, 1, 10, 2, "53"), (2, 1, 2, 10, 2, "127"), (0.5, 9, 3, 6, 4, "90"), (1e-12, 9, 2, 5, 1, "0"), (1e-12, 1, 3, 8, 1, "180"))), says="(a) 2, 53°. (b) 2, 127°. (c) 4, 90°. (d) 1, 0°. (e) 1, 180°.")
    a(2, _all([(_gain(0.5, 8), "1.33"), (0.5 / 0.75, "0.67"), (_gain(2, 8), "0.33"), (0.5 * _gain(2, 8), "0.17"), (exp(-pi / 8), "0.68"), (8 / root(2), "5.7")]) and close(_gain(4.25 / 4, 8), 5.7, rel=0.06) and close(_gain(3.75 / 4, 8), 5.7, rel=0.07), says="(a) 4 a second, Q = 8. (b) 0.67 mm and 0.17 mm. (c) 0.68. (d) 0.5 a second, the same as 4/Q.")
    three = lambda t: 2 * cos(t) + sin(t) - exp(-t) * (2 * cos(2 * t) + 1.5 * sin(2 * t))  # noqa: E731
    a(3, _solves(push(0, 4, lambda t: 3 * cos(t)), lambda t: cos(t) - cos(2 * t), times, 2) and _solves(push(0, 4, lambda t: 4 * cos(2 * t)), lambda t: t * sin(2 * t), times, 2) and _solves(push(2, 5, lambda t: 10 * cos(t)), three, times, 2) and close(three(0), 0) and close(three(1e-6) / 1e-6, 0, abs_=1e-5), says="(a) cos t − cos 2t. (b) t sin 2t. (c) 2 cos t + sin t − $$e^{-t}$$(2 cos 2t + 1.5 sin 2t).")
    a(4, close(4.5 / (0.75 * 3), 2) and close(4.5 / 9, 0.5) and close(_gain(1, 4), 4) and _all([(4.5 / math.hypot(27, 4.5), "0.16")]), says="(a) k = 9, F = 4.5, c = 0.75. (b) 4. (c) 0.16 cm.")
    a(5, rounds_to(1 - exp(-pi / 10), "0.27"), says="(a) True. (b) False. (c) True. (d) False. (e) False. (f) True.")
    q = pi / ln(1 / 0.99)
    w = 2 * pi / 3
    a(6, _all([(q, "313"), (0.02 / w**2, "0.00456"), (q * 0.02 / w**2, "1.43"), (1 - 0.99**20, "0.182"), (q * 0.02 / w**2 * (1 - 0.99**20), "0.26"), (q / 3, "104"), (q / 60, "5"), (1 / (1 / 3 - 1 / 3.1), "93"), (pi * 0.02 / w**2, "0.0143"), (20 * pi * 0.02 / w**2, "0.29")]), says="(a) x″ + ω₀²x = b cos ωt. (b) 1.43 m, and 0.26 m after a minute. (c) About 5 minutes. (d) 93 s. (e) Pull against the motion.")
    pump = lambda x: 2 * x * x / root(x**4 - 7.84 * x * x + 16)  # noqa: E731
    a(7, all(close(pump(x), 2 * x * x / 4 * _gain(x / 2, 5)) for x in (0.5, 1, 2, 6, 14)) and _all([(2 / root(0.0396), "10.05"), (1 / root(0.245), "2.02"), (7.84 / 32, "0.245")]) and all(pump(x) <= pump(1 / root(0.245)) for x in (1.9, 2, 2.01, 2.03, 2.1)), says="(a) The pull outwards has the factor ω². (b) c = 0.4, k = 4. (c) Q = 5, 200 turns. (d) 10.05 at x = 2.02. (e) It turns about the centre of mass. (f) Pass 200 quickly.")
    moon, sun, dam = 13.3 / 12.42, 13.3 / 12, 12.9 / 12.42
    a(8, _all([(moon, "1.071"), (1 / (moon**2 - 1), "6.8"), (_gain(moon, 5), "3.85"), (sun, "1.108"), (_gain(sun, 5), "3.14"), (0.46 * 3.14 / 3.85, "0.38"), (_late(moon, 5) / 360 * 12.42, "4.3"), (dam, "1.039"), (_gain(dam, 5), "4.5"), (100 * (_gain(dam, 5) / _gain(moon, 5) - 1), "17")]), says="(a) 6.8 and 3.85. (b) 3.14, and 0.38 instead of 0.46. (c) 4.3 hours. (d) It swings faster, and the tides rise by about 17 per cent.")
    a(9, all(rounds_to(_through(n / 20, 10), g) for n, g in ((5, "1.07"), (10, "1.33"), (15, "2.26"), (20, "10"), (30, "0.80"), (40, "0.34"))) and _all([(root(2), "1.41"), (0.7 * root(2), "0.99"), (_through(0.7, 10), "1.9")]) and _through(0.7 * root(2), 10) > 9.9, says="(a) 20 storeys. (b) 1.07, 1.33, 2.26, 10, 0.80, 0.34. (c) 1.41 times as long. (d) Lower houses crack into the resonance, higher ones out of it. (e) It is much quicker than the ground.")
    w = 2 * pi * 999e3
    q = w * 2e-4 / 10
    a(10, _all([(1e12 / (w * w * 2e-4), "127"), (q, "126"), (1008 / 999, "1.009"), (_gain(1008 / 999, q) / q, "0.40"), (999 / 2000, "0.5"), (1 / root(1 + 2.27**2), "0.40")]), says="(a) L, R, 1/C; ω₀ = 1/√(LC), Q = ω₀L/R. (b) 127 picofarads, Q = 126. (c) 0.40. (d) It would cut off the voice. (e) To a quarter.")
    a(11, all(all(_gain(r, q) <= q / root(1 - 1 / (4 * q * q)) + 1e-9 for r in (0.3, 0.7, 0.9, 1, 1.2)) and close(_gain(root(1 - 1 / (2 * q * q)), q), q / root(1 - 1 / (4 * q * q))) for q in (1, 2, 30)) and _all([(root(1 - 1 / 1800), "0.9997"), (30 / root(1 - 1 / 3600), "30.004"), (root(0.5), "0.707"), (1 / root(0.75), "1.155"), (_gain(0.5, root(0.5)), "0.97")]) and close(_gain(0.8, root(0.5)), 1 / root(1 + 0.8**4)), says="(a) As shown. (b) Hardly anything for 30, and 15 per cent for 1. (c) Q ≤ 0.707. (d) No hump: 1/√(1 + r⁴).")
    power = lambda x, c, k: 0.5 * c * x * x / ((k - x * x) ** 2 + (c * x) ** 2)  # noqa: E731
    sides = [root(9 + 0.25 / 4) + e * 0.25 for e in (-1, 1)]
    a(12, close(power(sides[0], 0.5, 9), power(3, 0.5, 9) / 2) and close(power(sides[1], 0.5, 9), power(3, 0.5, 9) / 2) and close(power(3, 0.5, 9), 1) and _all([(1.8 / 30, "0.06")]), says="(a), (b), (d) as shown. The push pays the friction. (c) At ω₀. (e) 0.06 steps a second.")
    w = 2 * pi * 0.95
    c = 0.007 * 2 * w * 250000
    a(13, _all([(w, "5.97"), (c / 300, "70"), ((c - 30000) / 250000, "-0.0364"), (ln(50) / 0.0182, "215"), (20 / 0.7, "28.6")]) and abs(c - 20900) < 20 and abs(c / 300 * 20 / 0.7 - 1990) < 3 and close(35 * 300 / c, 0.5, abs_=0.01), says="(a) As −300N in the friction. (b) 70. (c) 215 s. (d) There is a threshold; measure the friction. (e) 1,990. (f) The push has no clock of its own.")

    mile = 22 / 15
    a("whirls", _all([(42 * mile, "61.6"), (0.11 * 61.6 / 8, "0.85"), (0.847 / 0.2, "4.2"), (1 / (4.2**2 - 1), "0.06"), (0.2 * 8 / 0.11, "14.5"), (14.545 / mile, "9.9"), (3.3 * root(50), "23.3"), (3.3 * root(50) / mile, "15.9"), (5 * root(50), "35.4"), (5 * root(50) / mile, "24.1")]), says="where it became violent?")
    a("table", all(rounds_to(u * 0.2 * 39 / mile, v) for u, v in ((3.2, "17.0"), (3.5, "18.6"), (4.3, "22.9"), (5.15, "27.4"), (5.75, "30.6"))), says="| 0.020 | 30.6 |")
    d = 0.015 * 2 * pi * 0.2
    a("too quick", _all([(d, "0.0188"), (ln(2) / d, "37"), (0.2 * ln(2) / d, "7"), (2700 / 37, "73")]) and rounds_to(math.log10(2**73), "22"), says="2⁷³ is about 10²²")


# ----- 15.5 the laplace transform -----


def _weigh(f, s, breaks=(0, 60), n=6000):
    """The Laplace transform of f at s, by Simpson's rule on each stretch between the breaks."""
    total = 0.0
    for a, b in zip(breaks, breaks[1:]):
        h = (b - a) / n
        inner = sum((4 if k % 2 else 2) * f(a + k * h) * cmath.exp(-s * (a + k * h)) for k in range(1, n))
        total += h / 3 * (f(a + 1e-12) * cmath.exp(-s * a) + inner + f(b - 1e-12) * cmath.exp(-s * b))
    return total


def _pair(f, transform, breaks=(0, 60), points=(0.7, 1.3, 2.9, 1.1 + 0.8j)):
    """Do a function and its transform belong together?"""
    return all(close(abs(_weigh(f, s, breaks) - transform(s)), 0, abs_=1e-6) for s in points)


def _late_sum(r, h, t, breaks=(0,), n=4000):
    """The convolution of r and h at the time t; `breaks` are the times at which r jumps."""
    edges = [b for b in breaks if b < t] + [t]
    return sum(_area(lambda u: r(u) * h(t - u), a + 1e-12, b - 1e-12, n) for a, b in zip(edges, edges[1:]))


@page(S + "the-laplace-transform/")
def _(a):
    pi, exp, ln, root, cos, sin = math.pi, math.exp, math.log, math.sqrt, math.cos, math.sin
    times = [0.3 * k for k in range(1, 14)]
    kick = lambda t: t * exp(-t) if t > 0 else 0.0  # noqa: E731
    g = lambda t: 1 - (1 + t) * exp(-t) if t > 0 else 0.0  # noqa: E731
    rain = 10e6 * 0.02 / 86400

    a("record", _all([(rain / 2 * kick(t), v) for t, v in ((0.5, "0.35"), (1, "0.43"), (1.5, "0.39"), (2.5, "0.24"), (3.5, "0.12"), (4.5, "0.06"))]), says="| m³/s | 0.35 | 0.43 | 0.39 |")
    lump = [0.70, 0.78, 0.48, 0.24, 0.12]
    sums = [sum(lump[k - j] for j in range(3) if k >= j) for k in range(5)]
    a("three noons", [round(v, 2) for v in sums] == [0.70, 1.48, 1.96, 1.50, 0.84], says="| **together** | **0.70** | **1.48** | **1.96** | **1.50** | **0.84** |")
    wet = lambda u: 1.0 if u < 3 else 0.0  # noqa: E731
    a("convolution", all(close(_late_sum(wet, kick, t, (0, 3)), g(t) - g(t - 3), abs_=1e-6) for t in (0.5, 2, 3.157, 5)), says="With thinner and thinner slices of rain it becomes an integral.")
    r, h = [2, 1], [3, 4, 1]
    out = [sum(r[i] * h[n - i] for i in range(2) if 0 <= n - i < 3) for n in range(4)]
    weigh = lambda xs, q: sum(x * q**k for k, x in enumerate(xs))  # noqa: E731
    a("weights", out == [6, 11, 6, 1] and weigh(r, 0.5) == 2.5 and weigh(h, 0.5) == 5.25 and weigh(out, 0.5) == 13.125 and all(close(weigh(r, q) * weigh(h, q), weigh(out, q)) for q in (1 / 3, 0.9, 2)) and rounds_to(ln(2), "0.693"), says="And 2.5 · 5.25 = 13.125.")
    a("dictionary", _pair(kick, lambda s: 1 / (s + 1) ** 2) and _pair(lambda t: 1, lambda s: 1 / s, points=(0.7, 1.3)) and _pair(lambda t: t**3, lambda s: 6 / s**4, points=(0.9, 1.3)) and _pair(lambda t: cos(2 * t), lambda s: s / (s * s + 4), points=(0.7, 1.3)) and _pair(lambda t: sin(2 * t), lambda s: 2 / (s * s + 4), points=(0.7, 1.3)) and rounds_to(1 / 1.5**2, "0.44"), says="| cos ωt | s/(s² + ω²) |")
    y = lambda t: 3 - 6 * exp(-t) + 3 * exp(-2 * t)  # noqa: E731
    a("first solution", _solves(lambda t, u, v: 6 - 3 * v - 2 * u, y, times, 2) and close(y(0), 0) and close(y(1e-6) / 1e-6, 0, abs_=1e-5) and _pair(y, lambda s: 6 / (s * (s * s + 3 * s + 2)), points=(0.7, 1.3)), says="*Check at the start.* 3 − 6 + 3 = 0")
    a("double zero", _pair(g, lambda s: 1 / (s * (s + 1) ** 2), points=(0.7, 1.3)), says="The finger gives A = 1 and C = 1/(−1) = −1")
    a("complex zeros", _pair(lambda t: exp(-2 * t) * (cos(3 * t) + 5 / 3 * sin(3 * t)), lambda s: (s + 7) / (s * s + 4 * s + 13)), says="The top was written with s + 2")
    a("switch", _pair(wet, lambda s: (1 - cmath.exp(-3 * s)) / s, (0, 3)) and abs(1 + cmath.exp(-1j * pi)) < 1e-12, says="Rain that starts now and stops after three days")
    a("start and end", close(1e-7 * 6 / (1e-7 * (1e-14 + 3e-7 + 2)), 3, rel=1e-6), says="At s = 0 this is 3.")

    top = 3 * exp(3) / (exp(3) - 1)
    flow = lambda t: rain * (g(t) - g(t - 3))  # noqa: E731
    rows = [(1, "0.264", "0.61"), (2, "0.594", "1.37"), (3, "0.801", "1.85"), (4, "0.644", "1.49"), (5, "0.366", "0.85"), (6, "0.182", "0.42")]
    a("ex1 table", all(_all([(g(t) - g(t - 3), d), (flow(t), v)]) for t, d, v in rows) and _all([(g(4), "0.908"), (g(5), "0.960"), (g(6), "0.983")]), says="| 4 | 0.908 | 0.264 | 0.644 | 1.49 |")
    a("ex1 top", _all([(rain, "2.315"), (exp(3), "20.09"), (60.26 / 19.09, "3.157"), (g(3.157), "0.8231"), (g(0.157), "0.0111"), (2.315 * 0.812, "1.88"), (0.157 * 24, "3.8"), (600000 * 0.3679 / 86400, "2.55"), (100 * (1 - 1.88 / 2), "6"), (1.88 / 2.55, "0.74")]) and close(top, 3.157, abs_=5e-4) and all(flow(top) >= flow(top + d) for d in (-0.05, 0.05)), says="The highest water comes 3.8 hours *after the rain has stopped*.")
    stream = lambda s, years: (1 - exp(-s * years)) / s  # noqa: E731
    pause = exp(-0.1)
    a("ex2", _all([(20 * exp(-1), "7.358"), (stream(0.05, 20), "12.642"), (100000 / 12.642, "7910"), (pause, "0.90484"), (12.642 * 0.90484, "11.439"), (100000 / 11.439, "8742"), (100000 * exp(0.1), "110517"), (110517 / 12.642, "8742"), (1 - exp(-0.6), "0.4512"), (stream(0.03, 20), "15.04"), (15.04 * 0.9048, "13.61"), (exp(0.4), "1.4918"), (20 * 8742, "174840")]) and abs(100000 / 13.61 - 7350) < 5 and abs(7350 * 1.492 - 10970) < 6 and abs(7350 * 0.4918 / 0.02 - 180700) < 60, says="With growing payments: 7,350 · (1.4918 − 1)/0.02 = 180,700.")
    debt = _follow(lambda t, b: 0.05 * b - (0 if t < 2 else 8741.77), 0, 100000.0, 2, 2000)
    debt = _follow(lambda t, b: 0.05 * b - 8741.773, 2, debt, 22, 4000)
    a("ex2 as an equation", abs(debt) < 1, says="b(0) is the present value of p")
    bottom = lambda s, k: s**3 + 2 * s**2 + s + k  # noqa: E731
    house = lambda k: lambda t, u: [k * (1 - u[2]), u[0] - u[1], u[1] - u[2]]  # noqa: E731
    warm = lambda k, t: _follow(house(k), 0, [0.0, 0.0, 0.0], t, 3000)[2]  # noqa: E731
    pole = 0.0873 + 1.1713j
    a("ex3", abs(bottom(pole, 3)) < 1e-3 and abs(bottom(-2.1746, 3)) < 1e-3 and _all([(2 * pi / 1.17, "5.4"), (exp(0.087 * 5.4), "1.6"), (4 / 27, "0.15")]) and abs(bottom(1j, 2)) < 1e-12 and all(close(bottom(s, 4 / 27), (s + 1 / 3) ** 2 * (s + 4 / 3), abs_=1e-12) for s in (0.3, 1, -2)) and warm(3, 1.7) > 1 and warm(3, 3.09) > 2.1 and warm(3, 5.77) < -0.4 and close(warm(4 / 27, 12.5), 0.9, abs_=2e-3) and close(warm(0.3, 5.95), 0.9, abs_=2e-3) and close(warm(0.3, 9.47), 1.09, abs_=2e-3), says="It has 90 per cent after 12.5 hours.")
    a("a switch without a shift", _pair(lambda t: t if t > 3 else 0.0, lambda s: cmath.exp(-3 * s) * (1 / s**2 + 3 / s), (0, 3, 60), points=(0.7, 1.3)), says="write the function in terms of t − 3")

    a(1, _pair(lambda t: 5 + 2 * t, lambda s: 5 / s + 2 / s**2, points=(0.7, 1.3)) and _pair(lambda t: 3 * exp(-2 * t) - exp(-5 * t), lambda s: 3 / (s + 2) - 1 / (s + 5)) and _pair(lambda t: exp(-t) * sin(4 * t), lambda s: 4 / ((s + 1) ** 2 + 16)) and _pair(lambda t: t * t * exp(-3 * t), lambda s: 2 / (s + 3) ** 3) and _pair(lambda t: 4.0, lambda s: 4 / s * (1 - cmath.exp(-s)), (0, 1)) and _pair(lambda t: cos(t) ** 2, lambda s: 1 / (2 * s) + s / (2 * (s * s + 4)), points=(0.7, 1.3)), says="(a) 5/s + 2/s². (b) 3/(s + 2) − 1/(s + 5). (c) 4/((s + 1)² + 16). (d) 2/(s + 3)³. (e) and (f) as above.")
    a(2, _pair(lambda t: 5 * exp(-3 * t), lambda s: 5 / (s + 3)) and _pair(lambda t: 2 * sin(3 * t), lambda s: 6 / (s * s + 9), points=(0.7, 1.3)) and _pair(lambda t: 0.4 * exp(-3 * t) + 0.6 * exp(2 * t), lambda s: (s + 1) / (s * s + s - 6), points=(2.9, 3.4)) and _pair(lambda t: exp(-t) * (2 * cos(2 * t) + sin(2 * t) / 2), lambda s: (2 * s + 3) / (s * s + 2 * s + 5)) and _pair(lambda t: exp(-(t - 2)) if t > 2 else 0.0, lambda s: cmath.exp(-2 * s) / (s + 1), (0, 2, 60)) and _pair(lambda t: 4 * t - 2 + 2 * exp(-2 * t), lambda s: 8 / (s * s * (s + 2)), points=(0.7, 1.3)), says="(a) $$5e^{-3t}$$. (b) 2 sin 3t. (c) $$0.4e^{-3t} + 0.6e^{2t}$$. (d) $$e^{-t}\\left(2\\cos 2t + \\tfrac12\\sin 2t\\right)$$. (e) 0, then $$e^{-(t-2)}$$ from t = 2 on. (f) $$4t - 2 + 2e^{-2t}$$.")
    b3 = lambda t: 3 * exp(-t) - exp(-3 * t)  # noqa: E731
    a(3, _solves(lambda t, u: 10 - 2 * u, lambda t: 5 - 4 * exp(-2 * t), times) and _solves(lambda t, u, v: -4 * v - 3 * u, b3, times, 2) and close(b3(0), 2) and close((b3(1e-6) - 2) / 1e-6, 0, abs_=1e-5) and _solves(lambda t, u, v: t - u, lambda t: t - sin(t), times, 2) and _solves(lambda t, u, v: -2 * v - 2 * u, lambda t: exp(-t) * sin(t), times, 2) and close(exp(-1e-7) * sin(1e-7) / 1e-7, 1, rel=1e-5), says="(a) $$5 - 4e^{-2t}$$. (b) $$3e^{-t} - e^{-3t}$$. (c) t − sin t. (d) $$e^{-t}\\sin t$$.")
    a(4, _all([(ln(10) / 0.3, "7.7"), (exp(pi), "23")]) and _pair(lambda t: 1 - exp(-t), lambda s: 1 / (s * (s + 1)), points=(0.7, 1.3)), says="(a) 1 C, 2 A, 3 D, 4 B. (b) It has a pole at 0. (c) 7.7 s. (d) Map 2.")
    a(5, _pair(lambda t: exp(-t) - exp(-2 * t), lambda s: 1 / ((s + 1) * (s + 2))) and _pair(lambda t: 2 * exp(-t) - exp(-2 * t), lambda s: (s + 3) / ((s + 1) * (s + 2))), says="(a), (d), (e), (g) true. (b), (c), (f) false.")

    def times_(p, q):
        """The product of two polynomials."""
        full = [0] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for j, z in enumerate(q):
                full[i + j] += x * z
        return full

    def shared(flows, drops, n):
        """The first n numbers of flow / rain, lowest power first."""
        found = []
        for k in range(n):
            now = flows[k] if k < len(flows) else 0
            found.append((now - sum(drops[j] * found[k - j] for j in range(1, len(drops)) if k >= j)) / drops[0])
        return found

    wrong = shared([2.2, 7, 9, 5, 1], [1, 2, 1], 6)
    slip = shared([0.2], [2, 1], 4)
    a(6, times_([1, 2, 1], [2, 3, 1]) == [2, 7, 9, 5, 1] and shared([2, 7, 9, 5, 1], [1, 2, 1], 6) == [2, 3, 1, 0, 0, 0] and times_([3, 0, 2], [2, 3, 1]) == [6, 9, 7, 6, 2] and all(close(x, z, abs_=1e-9) for x, z in zip(wrong, [2.2, 2.6, 1.6, -0.8, 1.0, -1.2])) and all(close(x, z, abs_=1e-9) for x, z in zip(slip, [0.1, -0.05, 0.025, -0.0125])), says="(a) 2, 3, 1. (b) Yes, 4 · 6 = 24. (c) 6, 9, 7, 6, 2. (d) 2.2, 2.6, 1.6, −0.8, 1.0, −1.2: the errors grow. (e) It dies out. The heaviest hour should come first, and then the rain should only get weaker.")

    def beyond(means, t):
        """The chance that a chain of clocks without memory takes longer than t."""
        return sum(exp(-t / m) * math.prod(m / (m - k) for k in means if k != m) for m in means)

    a(7, _all([(1 / 0.24, "4.167"), (beyond((2, 3, 5), 20), "0.071"), (4.167 * exp(-4), "0.0763"), (4.5 * exp(-20 / 3), "0.0057"), (1.333 * exp(-10), "0.0001"), (100 * beyond((2, 3, 5), 20), "7.1"), (100 * beyond((1, 3, 5), 20), "5.4"), (100 * beyond((2, 1.5, 5), 20), "4.3"), (100 * beyond((2, 3, 2.5), 20), "1.5")]) and close(beyond((2, 3, 5), 0), 1) and close(_area(lambda t: beyond((2, 3, 5), t), 0, 200), 10, rel=1e-5), says="(a) 1/((1 + 2s)(1 + 3s)(1 + 5s)). (b) 10 days. (c) See above. (d) 7 per cent. (e) 5.4, 4.3 and 1.5 per cent. Help the slowest office.")
    clap = [0.6**k for k in range(12)]
    a(8, all(close(clap[k] - 0.6 * clap[k - 1], 0, abs_=1e-12) for k in range(1, 12)) and _all([(clap[1] - 0.5, "0.1"), (clap[2] - 0.5 * clap[1], "0.06"), (clap[3] - 0.5 * clap[2], "0.036"), (1.25**10, "9.3"), (1 / 1.25, "0.8")]) and ln(1.25) / 0.3 > 0, says="(a) 1/(1 − 0.6$$e^{-sT}$$). (b) x(t) = y(t) − 0.6 y(t − T), one subtraction. (c) 1, 0, 0, …. (d) 1, 0.1, 0.06, 0.036, …. (e) An infinite series, or x(t) = y(t) − 0.6 x(t − T). With 1.25 every error grows.")
    level = lambda t: 5 * (1 - exp(-t / 10)) - 3 * (1 - exp(-t / 2))  # noqa: E731
    low = ln(3) / 0.4
    a(9, _all([(low, "2.75"), (level(low), "-1.04"), (5 * (1 - exp(-0.9)), "2.967"), (3 * (1 - exp(-4.5)), "2.967"), (2 * pi / 0.33, "19"), (root(60 - 16) / 20, "0.33"), (root(2.2 / 20), "0.33")]) and all(level(low) <= level(low + d) for d in (-0.1, 0.1)) and close((level(1e-6)) / 1e-6, -1, rel=1e-4) and all(close(5 / (1 + 10 * s) - 3 / (1 + 2 * s), (2 - 20 * s) / ((1 + 10 * s) * (1 + 2 * s))) for s in (0.3, 1, 2)) and abs(20 * (0.2 + 0.3317j) ** 2 - 8 * (0.2 + 0.3317j) + 3) < 1e-3 and 42 < exp(0.2 * 2 * pi / 0.3317) < 48, says="(a) It sinks at 1 cm a minute, is lowest at 2.75 min with −1.04 cm, is back at 9 min and ends at +2 cm. (b) (2 − 20s)/((1 + 10s)(1 + 2s)), poles −0.1 and −0.5, top zero at +0.1. (c) K < 0.6. (d) Swings of 19 minutes that grow 45 times. Wait.")
    m = lambda t: (t - 1 + exp(-t)) / 4  # noqa: E731
    life = lambda t: t / 4 * exp(-t / 2)  # noqa: E731
    a(10, _all([(1000 * (m(k) - m(k - 1)), v) for k, v in ((1, "92"), (2, "192"), (3, "229"), (4, "242"))]) and _all([(m(1), "0.0920"), (m(2), "0.2838"), (m(3), "0.5124"), (m(4), "0.7546"), (m(0.5), "0.027")]) and _pair(life, lambda s: 1 / (1 + 2 * s) ** 2) and close(_area(lambda t: t * life(t), 0, 120), 4, rel=1e-5) and all(close(m(t), _area(life, 0, t) + _area(lambda u: life(u) * m(t - u), 0, t), rel=1e-5) for t in (1, 3, 6)), says="(a) 1/(1 + 2s)². (b) See above. (c) (t − 1 + $$e^{-t}$$)/4. (d) 92, 192, 229, 242, then 250 a year. (e) The number will nearly triple. The first year is a guide only if batteries do not age.")
    a(11, all(close(_weigh(lambda t: sin(t) / t if t else 1.0, s).real, pi / 2 - math.atan(s), abs_=1e-6) for s in (0.7, 1.5, 3)) and close(_area(lambda t: (exp(-t) - exp(-3 * t)) / t, 1e-9, 60), ln(3), rel=1e-4), says="(a) See above. (b) π/2 − arctan s. (c) The rest is below 1/N for all s at once. (d) ln 3.")
    big = root(2 * 9.81) / pi
    drop = lambda y: _area(lambda v: big / (root(y) * sin(v)) / root(2 * 9.81 * y * cos(v) ** 2) * 2 * y * sin(v) * cos(v), 0, pi / 2)  # noqa: E731
    roll = lambda y: _follow(lambda t, u: [u[1], -9.81 / (2 * big**2) * u[0]], 0, [2 * big * root(y), 0.0], 1.0)[0]  # noqa: E731
    a(12, _all([(big, "1.410"), (2 * big, "2.82"), (big**2, "1.99"), (big**2 / 2, "0.99")]) and all(close(drop(y), 1, rel=1e-6) for y in (0.4, 1, 1.6)) and all(close(roll(y), 0, abs_=1e-6) for y in (0.4, 1, 1.6)) and close(root(9.81 / (2 * big**2)), pi / 2), says="(a) $$\\int_0^y f(u)/\\sqrt{2g(y-u)}\\,du$$, a convolution. (b) C/√u with C = T√(2g)/π. (c) y = ℓ²/(4C²), a pure swing. (d) 2.82 m, and at most 1.99 m high.")

    def climbed(n, t):
        """Share of the signal at the end of n stations at the time t."""
        term, total = exp(-n * t), 0.0
        for k in range(n):
            total += term
            term *= n * t / (k + 1)
        return 1 - total

    until = lambda fn, end, level: _first(lambda t: -fn(t), end, -level)  # noqa: E731
    rise = lambda n: until(lambda t: climbed(n, t), 6.0, 0.9) - until(lambda t: climbed(n, t), 6.0, 0.1)  # noqa: E731
    a(13, _all([(rise(1), "2.20"), (rise(10), "0.80"), (rise(100), "0.256"), (2.56 / root(10), "0.81"), (ln(9), "2.197")]) and close((1 + 0.7 / 1e6) ** -1e6, exp(-0.7), rel=1e-5) and 1.15 < 2.56 / rise(1) < 1.18, says="(a) 1/(1 + s/n)ⁿ, and $$e^{-s}$$ in the limit. (b) A pure delay by 1, without poles. (c) 1 and 1/√n. (d) 2.56/√n: 2.56, 0.81, 0.256. (e) The smear grows like √n, but the delay like n.")

    hump = root(4 * pi)
    half = until(g, 10.0, 0.5)
    a("paper counts", _all([(root(2 * pi), "2.51"), (root(2 * pi * 7 / 16), "1.66"), (2.507 * 0.661, "1.66"), (root(16 / 7), "1.51"), (2.507 * 7, "17.5"), (2 * ln(1000), "13.8"), (exp(0.5), "1.65"), (10 * root(3), "17.3"), (root(6) * 1000 ** (1 / 6), "7.7"), (root(14) * 1000 ** (1 / 14), "6.1"), (half, "1.678"), (ln(2), "0.693"), (hump, "3.54")]) and all(close(1 - 0.75 * s + 0.5 * s * s, (1 + s / 4) / (1 + s / 2) ** 2, abs_=2 * s**3) for s in (0.01, 0.02)), says="So $$T_{D}$$ = ¾.")
    gap = lambda n: root(2 * pi * n) / (n * rise(n))  # noqa: E731
    a("paper ten per cent", _all([(100 * (gap(1) - 1), "14"), (100 * (root(2 * pi) / 2 - 1), "25"), (100 * (gap(2) - 1), "6"), (100 * (gap(4) - 1), "2")]), says="it differs by 14 per cent")
    w = root(1 - 0.75**2)
    over = lambda t: 1 - exp(-0.75 * t) * (cos(w * t) + 0.75 / w * sin(w * t))  # noqa: E731
    a("paper overshoot", rounds_to(100 * (max(over(k / 200) for k in range(3000)) - 1), "3") and rounds_to(root(2 * pi * 0.25), "1.25") and rounds_to(until(over, 6.0, 0.9) - until(over, 6.0, 0.1), "2.3"), says="is 1.25 instead of about 2.3")


# ----- 15.6 systems of linear differential equations -----


def _state(rows, start, t, push=None, n=2000):
    """The state of x' = A x + push at the time t."""
    push = push or [0.0] * len(start)
    rule = lambda s, u: [sum(r * v for r, v in zip(row, u)) + b for row, b in zip(rows, push)]  # noqa: E731
    return _follow(rule, 0, [float(v) for v in start], t, n)


def _times(p, q):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*q)] for row in p]


def _table(rows, t=1.0):
    """The matrix exponential by its columns: what becomes of (1, 0, ...), (0, 1, ...) and so on."""
    size = len(rows)
    columns = [_state(rows, [float(i == j) for i in range(size)], t) for j in range(size)]
    return [list(row) for row in zip(*columns)]


def _same(p, q, abs_=1e-6):
    return all(close(x, y, abs_=abs_) for r, s in zip(p, q) for x, y in zip(r, s))


@page(S + "systems-of-linear-differential-equations/")
def _(a):
    pi, exp, ln, root, cos, sin = math.pi, math.exp, math.log, math.sqrt, math.cos, math.sin
    body = [[-0.21, 0.05], [0.16, -0.05]]
    split = lambda x, y: ((4 * x - y) / 24, (4 * x + 5 * y) / 24)  # noqa: E731
    blood = lambda x, y: lambda t: 5 * split(x, y)[0] * exp(-0.25 * t) + split(x, y)[1] * exp(-0.01 * t)  # noqa: E731
    a("mixtures", _same([_state(body, [20, 80], 30)], [[20 * exp(-0.3), 80 * exp(-0.3)]]) and _same([_state(body, [5, -4], 9)], [[5 * exp(-2.25), -4 * exp(-2.25)]]) and _all([(-10.5 + 2.5, "-8"), (8 - 2.5, "5.5"), (-4.2 + 4, "-0.2"), (3.2 - 4, "-0.8")]), says="*Both lose exactly 1 per cent.*")
    rows = {2: ("66.9", "24.9", "91.8"), 5: ("39.7", "44.3", "84.0"), 7: ("30.0", "50.6", "80.6"), 10: ("21.9", "54.9", "76.8"), 30: ("12.4", "49.4", "61.7"), 60: ("9.1", "36.6", "45.7")}
    a("table", all(_all(list(zip((*_state(body, [100, 0], t), sum(_state(body, [100, 0], t))), r))) for t, r in rows.items()), says="| 7 | 30.0 | 50.6 | 80.6 |")
    x, y, sleeps, rests = 0.0, 0.0, [], []
    for _ in range(5):
        x += 100
        nap = _first(blood(x, y), 200, 30)
        c1, c2 = split(x, y)
        x, y = 30.0, -4 * c1 * exp(-0.25 * nap) + 4 * c2 * exp(-0.01 * nap)
        sleeps.append(nap)
        rests.append((c1, c2, y))
    a("doses", _all(list(zip(sleeps, ("7", "15", "39", "44", "44")))) and _all([(5 * rests[1][0], "97.8"), (rests[1][1], "32.2"), (rests[2][1], "44.4"), (100 * ln(rests[1][1] / 30), "7"), (rests[0][2], "51")]), says="After the third dose the slow part is 44.4. It needs 39 minutes to fall to 30.")
    a("seven minutes", _all([(v, s) for r, t in zip(_table(body, 7.0), (("0.300", "0.158"), ("0.506", "0.806"))) for v, s in zip(r, t)]) and _same(_times(_table(body, 3.0), _table(body, 4.0)), _table(body, 7.0)), says="to wait 3 minutes and then 4 is to wait 7.")
    a("too few", _same(_table([[-1, 0], [1, -1]], 1.7), [[exp(-1.7), 0], [1.7 * exp(-1.7), exp(-1.7)]]), says="The series for $$e^{Nt}$$ stops after two terms.")

    drive = [[0, -1], [0.1, -0.2]]
    gap = lambda t: -20 * exp(-0.1 * t) * sin(0.3 * t)  # noqa: E731
    faster = lambda t: exp(-0.1 * t) * (6 * cos(0.3 * t) - 2 * sin(0.3 * t))  # noqa: E731
    near = math.atan(3) / 0.3
    a("ex1", all(_same([_state(drive, [0, 6], t)], [[gap(t), faster(t)]]) for t in (1, 4, 13)) and _all([(math.atan(3), "1.249"), (near, "4.16"), (sin(1.249), "0.949"), (exp(-0.416), "0.660"), (gap(near), "-12.5"), (40 + gap(near), "27.5"), (near + pi / 0.3, "14.6"), (gap(near + pi / 0.3), "4.4"), (6 / root(0.1), "19"), (root(0.1), "0.316")]), says="*The gap falls to 27.5 metres.* Half a turn later, at 14.6 seconds, it is too large by 4.4 metres.")
    slow, quick = ln(2) / 66, ln(2) / 6
    cow = [[-slow, 0], [slow, -quick]]
    active = lambda t: quick / slow * _state(cow, [1, 0], t)[1]  # noqa: E731
    best = ln(11) / (quick - slow)
    a("ex2", _all([(slow, "0.0105"), (quick, "0.1155"), (quick - slow, "0.1050"), (best, "22.8"), (exp(-slow * best), "0.787"), (exp(-quick * best), "0.072"), (active(best), "0.787"), (exp(-3 * slow), "0.969"), (exp(-3 * quick), "0.707"), (active(3), "0.288"), (100 * active(3) / active(best), "37")]) and active(best) > max(active(best - 1), active(best + 1)) and close(active(300) / exp(-slow * 300), 1.1, rel=1e-6), says="(c) After 22.8 hours. (d) 0.787 of λ₁M₀, and 0.288 after three hours. (e) The daughter, by 10 per cent.")
    link = lambda f, n: [[-1.0 if i == j else f if i == j + 1 else 0.0 for j in range(n)] for i in range(n)]  # noqa: E731
    wave = lambda k, t, f=2: 100 * (f * t) ** k / math.factorial(k) * exp(-t)  # noqa: E731
    whole = _state(link(2.0, 5), [100, 0, 0, 0, 0], 2.5)
    told = [[-1, 0, 0], [2, -1, 0], [2, 0, -1]]
    a("ex3", all(close(v, wave(k, 2.5), rel=1e-6) for k, v in enumerate(whole)) and _all([(wave(k, k), s) for k, s in enumerate(("100", "74", "108", "179", "313"))]) and all(wave(k, k) > max(wave(k, k - 0.1), wave(k, k + 0.1)) for k in range(1, 5)) and all(wave(k, k, 1) < 100 for k in range(1, 9)) and _all([(v, "74") for v in _state(told, [100, 0, 0], 1)[1:]]), says="Then all four have $$200\\,t\\,e^{-t}$$, and that is 74 at most, though everyone still orders double.")
    a("alone", _all([(ln(2) / 0.21, "3.3"), (_first(blood(100, 0), 60, 50), "3.6"), (_first(blood(100, 0), 60, 25), "8.6"), (blood(100, 0)(30), "12"), (100 * exp(-6.3), "0.2")]), says="a quarter is left after 8.6 minutes, and after 30 minutes 12 per cent and not 0.2.")

    grow = lambda t: [2 * exp(3 * t) + exp(-t), 2 * exp(3 * t) - exp(-t)]  # noqa: E731
    pairs = [([[1, 2], [2, 1]], [3, 1], grow), ([[0, 1], [-4, 0]], [1, 0], lambda t: [cos(2 * t), -2 * sin(2 * t)]), ([[-3, 1], [0, -3]], [2, 5], lambda t: [(2 + 5 * t) * exp(-3 * t), 5 * exp(-3 * t)])]
    a(1, all(_same([_state(m, s, t)], [f(t)]) for m, s, f in pairs for t in (0.4, 1.1)), says="(a) $$(2e^{3t} + e^{-t},\\ 2e^{3t} - e^{-t})$$. (b) (cos 2t, −2 sin 2t). (c) $$((2 + 5t)e^{-3t},\\ 5e^{-3t})$$.")
    shapes = [([[-1, 0], [0, -3]], (-1, -3)), ([[0, 1], [1, 0]], (1, -1)), ([[0, -2], [2, 0]], (2j, -2j)), ([[-1, 2], [-2, -1]], (-1 + 2j, -1 - 2j)), ([[-3, 0], [0, -1]], (-3, -1))]
    a(2, all(close(abs(p + q - m[0][0] - m[1][1]), 0) and close(abs(p * q - m[0][0] * m[1][1] + m[0][1] * m[1][0]), 0) for m, (p, q) in shapes) and _state([[0, -2], [2, 0]], [1, 0], 0.1)[1] > 0 > _state([[-1, 2], [-2, -1]], [1, 0], 0.1)[1], says="(a) R, (b) Q, (c) S, (d) P, (e) is left over.")
    masses = [[0, 0, 1, 0], [0, 0, 0, 1], [-2, 1, 0, 0], [1, -2, 0, 0]]
    third = _state([[0, 1, 0], [0, 0, 1], [-1, 2, 0]], [1, 1, 1], 2)
    a(3, close(third[0], exp(2), rel=1e-6) and _same([_state([[0, 1], [-6, -5]], [1, -2], 1)], [[exp(-2), -2 * exp(-2)]]) and _same([_state(masses, [1, 1, 0, 0], 0.8)[:2], _state(masses, [1, -1, 0, 0], 0.8)[:2]], [[cos(0.8)] * 2, [cos(0.8 * root(3)), -cos(0.8 * root(3))]]), says="(a) rows (0, 1) and (−6, −5), λ = −2 and −3. (b) rows (0, 1, 0), (0, 0, 1), (−1, 2, 0). (c) 4 by 4; ω = 1 and √3.")
    a(4, _same(_table([[2, 0], [0, -1]], 0.7), [[exp(1.4), 0], [0, exp(-0.7)]]) and _same(_table([[0, 1], [0, 0]], 0.7), [[1, 0.7], [0, 1]]) and _same(_table([[0, -1], [1, 0]], 0.7), [[cos(0.7), -sin(0.7)], [sin(0.7), cos(0.7)]]) and _same(_table([[2, 1], [0, 2]], 0.7), [[exp(1.4), 0.7 * exp(1.4)], [0, exp(1.4)]]) and _same(_table([[0, -1], [1, 0]], pi), [[-1, 0], [0, -1]]), says="(a) rows $$(e^{2t}, 0)$$, $$(0, e^{-t})$$. (b) rows (1, t), (0, 1). (c) rows (cos t, −sin t), (sin t, cos t). (d) $$e^{2t}$$ times rows (1, t), (0, 1). (e) −I; $$e^{i\\pi} = -1$$.")
    a(5, _same(_times(_table(body, 5.0), _table([[-v for v in r] for r in body], 5.0)), [[1, 0], [0, 1]]) and _state([[-1, -2], [-2, -1]], [1, -1], 2)[0] > 7 and _same([_state([[-1, 0], [0, -1]], [2, 3], 1)], [[2 / math.e, 3 / math.e]]), says="(a) true, (b) false, (c) false, (d) false, (e) false, (f) true.")

    fill = lambda t: 128 * (1 - exp(-0.05 * t))  # noqa: E731
    pump = lambda t: 2 + 6.4 * exp(-0.05 * t)  # noqa: E731
    held = _follow(lambda t, u: [-0.21 * u[0] + 0.05 * u[1] + pump(t), 0.16 * u[0] - 0.05 * u[1]], 0, [40.0, 0.0], 35)
    a(6, _same([held], [[40, fill(35)]]) and _all([(pump(t), s) for t, s in ((0, "8.4"), (10, "5.88"), (20, "4.35"), (40, "2.87"))] + [(fill(10), "50.4"), (fill(120), "127.7"), (5 * split(40, fill(10))[0], "22.8"), (split(40, fill(10))[1], "17.2"), (5 * split(40, fill(120))[0], "6.7"), (split(40, fill(120))[1], "33.3"), (_first(blood(40, fill(10)), 60, 30), "2.2"), (_first(blood(40, fill(120)), 60, 30), "11.6")]), says="(a) $$y = 128(1 - e^{-0.05t})$$. (b) $$u = 2 + 6.4e^{-0.05t}$$. (c) 8.4, 5.9, 4.4, 2.9, 2. It fills the muscles first. (d) About 2.2 and 11.6 minutes.")
    room = [[-0.2, 0.2], [0.004, -0.004]]
    wide = _follow(lambda t, u: [0.2 * (u[1] - u[0]) + 1.0 * (4 - u[0]), 0.004 * (u[0] - u[1])], 0, [20.0, 20.0], 5)
    tilted = _follow(lambda t, u: [0.2 * (u[1] - u[0]) + 0.3 * (4 - u[0]), 0.004 * (u[0] - u[1])], 0, [20.0, 20.0], 120)
    a(7, _all(list(zip((*wide, *tilted), ("6.7", "19.8", "8.8", "16.1")))) and _all([(_state(room, [6.7, 19.8], 10)[0], "17.9"), (_state(room, [8.8, 16.1], 10)[0], "15.0"), ((6.7 + 50 * 19.8) / 51, "19.54"), ((8.8 + 50 * 16.1) / 51, "15.96"), (exp(-2.04), "0.130"), (1 / 0.204, "4.9"), (12.84 * 0.13, "1.67"), (7.16 * 0.13, "0.93")]) and _same([_state(room, [50, -1], 6)], [[50 * exp(-1.224), -exp(-1.224)]]), says="(a) 0 with (1, 1), −0.204 with (50, −1); T + 50W stays. (b) About 17.9 °C. (c) About 15.0 °C, and at most 16.0. (d) The heat of the walls.")
    price = lambda s, t: _state([[-0.5, 0.5], [0.5, -0.5]], [186, 180], t, [-1, s])  # noqa: E731
    a(8, all(_same([price(-1, t)], [[183 - t + 3 * exp(-t), 183 - t - 3 * exp(-t)]]) for t in (1, 4, 23)) and _all(list(zip(price(-1, 23), ("160", "160")))) and _same([price(1, 40)], [[182, 184]]), says="(a) 0 with (1, 1), −1 with (1, −1). (b) There are none. (c) $$p, q = 183 - t \\pm 3e^{-t}$$; after 23 days. (d) p = 182, q = 184. (e) From a push along the direction that nothing holds.")
    ring = [[-0.1, 0, 0.1], [0.1, -0.1, 0], [0, 0.1, -0.1]]
    first = lambda t: 300 + 600 * exp(-0.15 * t) * cos(root(0.0075) * t)  # noqa: E731
    lowest = min(range(1, 6000), key=lambda k: first(k / 100)) / 100
    a(9, all(close(_state(ring, [900, 0, 0], t)[0], first(t), rel=1e-6) for t in (3, 12, 25)) and _all([(root(0.0075), "0.0866"), (pi / 2 / root(0.0075), "18.1"), (lowest, "24.2"), (first(lowest), "292"), (ln(200) / 0.15, "35.3")]), says="(a) each basin gets a tenth of its neighbour and loses a tenth. (b) λ = 0.1(1/w − 1): 0 and −0.15 ± 0.0866i. (c) as given. (d) No, it falls to 292 first. (e) After 35.3 minutes.")
    a(10, _all([(root(12), "3.46"), (ln(2) / root(12), "0.20"), (2 * pi / 5, "1.26"), (_state([[0, 1], [-25, -10]], [3, 0], 1)[0], "0.12"), (18 * 0.00674, "0.12")]) and abs(_state([[0, 1], [-25, 10]], [3, 0], 1)[0]) > abs(_state([[0, 1], [12, 0]], [3, 0], 1)[0]), says="(a) rows (0, 1), (12 − K, −C); it doubles every 0.20 s. (b) Rocking without end, period 1.26 s. (c) 0.12 degrees. (d) K > 12 and C > 0. (e) It throws you off.")

    up, down, both = [[0, 1], [0, 0]], [[0, 0], [1, 0]], [[0, 1], [1, 0]]
    half = _times(_table(up, 0.5), _table(down, 0.5))
    mirror = _times(_table(up, 0.5), _times(_table(down), _table(up, 0.5)))
    h = 1e-3
    short = [[(p - q) / h**2 for p, q in zip(r, s)] for r, s in zip(_times(_table(up, h), _table(down, h)), _table(both, h))]
    a(11, _same(_times(_table(up), _table(down)), [[2, 1], [1, 1]]) and _same(_times(_table(down), _table(up)), [[1, 1], [1, 2]]) and _same(_table(both), [[math.cosh(1), math.sinh(1)], [math.sinh(1), math.cosh(1)]]) and _all([(math.cosh(1), "1.543"), (math.sinh(1), "1.175")]) and _same(_times(half, half), [[1.8125, 1.125], [1.125, 1.25]]) and _same(mirror, [[1.5, 1.25], [1, 1.5]]) and _same(short, [[0.5, 0], [0, -0.5]], abs_=2e-3), says="(a) rows (2, 1), (1, 1) and rows (1, 1), (1, 2). (b) rows (1.543, 1.175), (1.175, 1.543). (c) Rows (1.813, 1.125), (1.125, 1.25); the error is about halved. (d) Rows (1.5, 1.25), (1, 1.5); wrong by 0.04 in the first corner and by 0.18 at most. (e) as shown.")
    patch = _table(body, 10.0)
    a(12, _all([(100 * (patch[0][0] * patch[1][1] - patch[0][1] * patch[1][0]), "7.4")]) and 3.2e6 < exp(15) < 3.4e6 and round(5 * 0.4 / 24 * exp(15), -4) == 270000, says="(a) as shown. (b) 7.4. (c) If the trace is 0, as for a swing without friction. (d) It grows to about 270,000 and is useless.")
    push = lambda t: math.hypot(*_state([[-1, 10], [0, -2]], [0, 1], t, n=300))  # noqa: E731
    top = max(push(k / 50) for k in range(1, 100))
    lean = lambda s: 2 - s * s / 4  # noqa: E731
    a(13, close(lean(root(8)), 0, abs_=1e-9) and lean(2.8) > 0 > lean(2.9) and rounds_to(root(8), "2.83") and rounds_to(top, "2.5") and push(0.01) < 1 < push(0.1) and rounds_to(10 * (0.5 - 0.25), "2.5"), says="(a) as shown. (b) ½(A + Aᵀ). (c) From $$\\lvert α\\rvert$$ > 2.83 on. (d) About 2.5. (e) There is no hump.")

    digits = lambda v, n: float(f"{v:.{n - 1}e}")  # noqa: E731
    terms = [digits((-5) ** k / math.factorial(k), 4) for k in range(30)]
    a("four digits", _all([(terms[k], s) for k, s in enumerate(("1", "-5", "12.5", "-20.83", "26.04", "-26.04", "21.70", "-15.50", "9.688", "-5.382", "2.691", "-1.223"))] + [(sum(terms), "0.00999"), (exp(-5), "0.00674"), (sum(abs(v) for v in terms), "148.4"), (1 / 148.4, "0.00674")]), says="The sum of all of them is 0.00999. The true value is 0.00674.")
    hard = [[-49, 24], [-64, 31]]
    power = [[float(i == j) for j in range(2)] for i in range(2)]
    for k in range(1, 17):
        power = [[v / k for v in r] for r in _times(power, hard)]
    after = [[v / 17 for v in r] for r in _times(power, hard)]
    big = 17**16 / math.factorial(16)
    e1 = exp(-1)
    a("the matrix", _same(_table(hard), [[-2 * e1, 1.5 * e1], [-4 * e1, 3 * e1]], abs_=1e-5) and _all([(-2 * e1, "-0.735759"), (1.5 * e1, "0.551819"), (-4 * e1, "-1.471518"), (3 * e1, "1.103638"), (big / 1e6, "2.33"), (power[0][0] / 1e6, "7.0"), (power[0][1] / 1e6, "-3.5"), (power[1][0] / 1e6, "9.3"), (power[1][1] / 1e6, "-4.7")]) and all(close(p, -q, rel=1e-6) for r, s in zip(power, after) for p, q in zip(r, s)), says="So the entries are 7.0, −3.5, 9.3 and −4.7 million.")
    small, chain = 0.5877, []
    for _ in range(5):
        small = digits(small * small, 4)
        chain.append(small)
    a("squaring", chain == [0.3454, 0.1193, 0.01423, 0.0002025, 4.101e-8] and close(0.5877 / exp(-17 / 32), 0.9997, abs_=0.0001) and rounds_to(exp(-17) * 1e8, "4.140") and rounds_to(sum((-17 / 32) ** k / math.factorial(k) for k in range(8)), "0.5879") and close(1 - 0.5313 + 0.1411 - 0.0250 + 0.0033 - 0.0004, 0.5877), says="Square 0.5877 five times: 0.3454, 0.1193, 0.01423, 0.0002025,")


# ----- 15.7 the phase plane and stability -----


def _roots_of(rows):
    """Trace, determinant and both eigenvalues of a table with two rows."""
    (p, q), (r, s) = rows
    t, d = p + s, p * s - q * r
    w = cmath.sqrt(t * t - 4 * d)
    return t, d, (t - w) / 2, (t + w) / 2


def _kind(rows):
    t, d, *_ = _roots_of(rows)
    if d < -1e-9:
        return "saddle"
    if abs(t) < 1e-9:
        return "centre?"
    return ("stable " if t < 0 else "unstable ") + ("spiral" if t * t < 4 * d else "node")


def _lens(rule, x, y, h=1e-5):
    """The matrix of the slopes at (x, y); the point must be at rest."""
    assert max(abs(v) for v in rule(x, y)) < 1e-6, (x, y, rule(x, y))
    right, left, up, down = rule(x + h, y), rule(x - h, y), rule(x, y + h), rule(x, y - h)
    return [[(right[i] - left[i]) / (2 * h), (up[i] - down[i]) / (2 * h)] for i in (0, 1)]


def _goes(rule, start, end, n=4000):
    """The state of the law (x, y)' = rule(x, y) at the time end."""
    return _follow(lambda t, u: list(rule(*u)), 0, [float(v) for v in start], end, n)


def _border(good, lo, hi, n=26):
    """The place between lo and hi where good(value) changes from true to false."""
    for _ in range(n):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if good(mid) else (lo, mid)
    return (lo + hi) / 2


@page(S + "the-phase-plane-and-stability/")
def _(a):
    pi, exp, ln, root, cos, sin = math.pi, math.exp, math.log, math.sqrt, math.cos, math.sin
    side, omega = (24**2 - 16.5**2) / (24**2 + 16.5**2), 4 * pi
    book = lambda t, u: [-u[1] * u[2], u[0] * u[2], -side * u[0] * u[1]]  # noqa: E731
    a("book", _all([(side, "0.36"), (root(side), "0.60"), (omega, "12.6"), (ln(2) / (0.6 * omega), "0.09")]) and 390 < exp(0.6 * omega * 0.8) < 440, says="At two turns a second Ω is 12.6, and the mistake doubles every 0.09 seconds. In a throw of 0.8 seconds it grows 400 times.")
    thrown = _follow(book, 0, [0.01 * omega, omega, 0.0], 0.785, 4000), _follow(book, 0, [0.01 * omega, omega, 0.0], 0.80, 4000)
    calm = _follow(book, 0, [omega, 0.01 * omega, 0.0], 3.0, 8000), _follow(book, 0, [0.01 * omega, 0.0, omega], 3.0, 8000)
    a("tumbles", thrown[0][1] > 0 > thrown[1][1] and calm[0][0] > 0.999 * omega and calm[1][2] > 0.999 * omega, says="After 0.79 seconds q goes through 0, and the book is in the middle of turning over.")
    swing = lambda x, v: (v, -sin(x) - 0.3 * v)  # noqa: E731
    low, high = _roots_of(_lens(swing, 0, 0)), _roots_of(_lens(swing, pi, 0))
    a("swing", _all([(low[3].real, "-0.15"), (low[3].imag, "0.99"), (high[3].real, "0.86"), (high[2].real, "-1.16")]) and _kind(_lens(swing, 0, 0)) == "stable spiral" and _kind(_lens(swing, pi, 0)) == "saddle", says="Then λ² + 0.3λ − 1 = 0, so λ = 0.86 and −1.16. One grows, one fades.")
    ends = lambda v, turns: _goes(swing, (0, v), 60)[0] < 2 * pi * turns - pi  # noqa: E731
    a("pushes", _all([(_border(lambda v: ends(v, 1), 2.0, 3.5, 14), "2.63"), (_border(lambda v: ends(v, 2), 3.5, 5.5, 14), "4.35")]), says="With a push of more than 2.63 the swing goes over, and with more than 4.35 it goes over twice.")
    inward, outward = (lambda x, y: (y - x**3, -x - y**3)), (lambda x, y: (y + x**3, -x + y**3))
    a("same lens", _kind(_lens(inward, 0, 0)) == _kind(_lens(outward, 0, 0)) == "centre?" and math.hypot(*_goes(inward, (0.5, 0), 20)) < 0.25 and math.hypot(*_goes(outward, (0.3, 0), 5)) > 0.31, says="It says \"centre\" for both. But in the first all paths come in, in the second all go out.")
    pumped = lambda x, v: (v, 0.2 * (1 - x * x) * v - x)  # noqa: E731
    late = [_follow(lambda t, u: list(pumped(*u)), 0, _goes(pumped, s, 100), k * 0.05, 20)[0] for s in ((0.1, 0), (4, 0)) for k in range(130)]
    a("loop", _all([(max(late[:130]), "2.000"), (max(late[130:]), "2.000")]) and close(_area(lambda t: 0.2 * (1 - 4 * cos(t) ** 2) * 4 * sin(t) ** 2, 0, 2 * pi), 0, abs_=1e-9), says="The computer finds 2.0004.")

    rivals = lambda x, y: (x * (1 - x - 2 * y), y * (1 - y - 2 * x))  # noqa: E731
    friends = lambda x, y: (x * (1 - x - y / 2), y * (1 - y - x / 2))  # noqa: E731
    third = _roots_of(_lens(rivals, 1 / 3, 1 / 3))
    a("ex1", [_kind(_lens(rivals, *p)) for p in ((0, 0), (1 / 3, 1 / 3))] == ["unstable node", "saddle"] and _roots_of(_lens(rivals, 1, 0))[0] < 0 < _roots_of(_lens(rivals, 1, 0))[1] and close(third[2].real, -1, abs_=1e-6) and close(third[3].real, 1 / 3, abs_=1e-6) and _all(list(zip(_goes(rivals, (0.03, 0.02), 8), ("0.72", "0.07")))) and _goes(rivals, (0.03, 0.02), 40)[0] > 0.999 and _kind(_lens(friends, 2 / 3, 2 / 3)) == "stable node" and _all([(_roots_of(_lens(friends, 2 / 3, 2 / 3))[0], "-1.333"), (_roots_of(_lens(friends, 2 / 3, 2 / 3))[1], "0.333")]), says="After eight years it has 72 per cent, and the second has 7.")
    herd = lambda k, w: lambda p, n: (0.5 * (10 - n - p), k * n * (p - 4 - w * (n - 6)))  # noqa: E731
    slow, quick, wise = (_roots_of(_lens(herd(*v), 4, 6)) for v in ((1, 0), (2, 0), (1, 0.5)))
    a("ex2", _kind(_lens(herd(1, 0), 10, 0)) == "saddle" and _all([(slow[3].imag, "1.714"), (2 * pi / slow[3].imag, "3.67"), (exp(-0.25 * 3.67), "0.40"), (quick[3].imag, "2.44"), (2 * pi / quick[3].imag, "2.58"), (exp(-0.25 * 2.58), "0.52"), (wise[0], "-3.5"), (wise[1], "4.5"), (wise[3].imag, "1.20"), (2 * pi / wise[3].imag, "5.2"), (exp(-1.75 * 5.2), "0.0001")]), says="(c) 3.67 years, and 40 per cent are left. (d) No: 2.58 years, 52 per cent left.")
    line = lambda d, w: (w, 31.4 * (0.5 - sin(d)))  # noqa: E731
    gap = math.acos(pi / 3 - root(3) / 2)
    dead = root(2 * (gap - pi / 6) / 15.7)
    falls = lambda t: _goes(line, (pi / 6 + 15.7 * t * t / 2, 15.7 * t), 3)[0] < 5 * pi / 6 + 0.5 and max(_goes(line, (pi / 6 + 15.7 * t * t / 2, 15.7 * t), k / 10, 400)[0] for k in range(1, 30)) < 5 * pi / 6  # noqa: E731
    a("ex3", _all([(root(31.4 * cos(pi / 6)), "5.2"), (31.4 * cos(pi / 6), "27.2"), (5.2 / 2 / pi, "0.83"), (pi / 3 - 0.866, "0.181"), (math.degrees(gap), "79.6"), (gap - pi / 6, "0.865"), (dead, "0.33")]) and falls(0.32) and not falls(0.35) and _kind(_lens(line, 5 * pi / 6, 0)) == "saddle", says="*A third of a second.*")

    one = [(lambda x, y: (y - x, 4 - x * x), {(2, 2): "stable spiral", (-2, -2): "saddle"}), (lambda x, y: (x * (3 - x - y), y * (x - 1)), {(0, 0): "saddle", (3, 0): "saddle", (1, 2): "stable spiral"}), (lambda x, y: (y, x - x**3), {(0, 0): "saddle", (1, 0): "centre?", (-1, 0): "centre?"})]
    height = lambda x, y: y * y / 2 - x * x / 2 + x**4 / 4  # noqa: E731
    a(1, all(_kind(_lens(f, *p)) == k for f, pts in one for p, k in pts.items()) and close(height(*_goes(one[2][0], (1.3, 0.2), 7)), height(1.3, 0.2), abs_=1e-7), says="(a) (2, 2) stable spiral, (−2, −2) saddle. (b) (0, 0) and (3, 0) saddles, (1, 2) stable spiral. (c) (0, 0) saddle, (±1, 0) centres, with E = y²/2 − x²/2 + x⁴/4.")
    tables = [([[1, 5], [2, -4]], "saddle"), ([[-3, 1], [1, -3]], "stable node"), ([[1, -4], [4, -2]], "stable spiral"), ([[2, 1], [-1, 1]], "unstable spiral"), ([[100, -101], [101, -101]], "stable spiral")]
    signs = [(p, q, r, s) for p in (0.99, 1.01) for q in (0.99, 1.01) for r in (0.99, 1.01) for s in (0.99, 1.01)]
    firm = [all(_kind([[m[0][0] * p, m[0][1] * q], [m[1][0] * r, m[1][1] * s]]) == k for p, q, r, s in signs) for m, k in tables]
    a(2, all(_kind(m) == k for m, k in tables) and firm == [True] * 4 + [False], says="(a) saddle, (b) stable node, (c) stable spiral, (d) unstable spiral, (e) stable spiral, (f) only (e).")
    lynx = lambda x: x * (1 - x) * (x - 0.3)  # noqa: E731
    slope = lambda x: (lynx(x + 1e-6) - lynx(x - 1e-6)) / 2e-6  # noqa: E731
    top = max(range(1000), key=lambda k: lynx(k / 1000)) / 1000
    a(3, _all([(slope(0), "-0.30"), (slope(0.3), "0.21"), (slope(1), "-0.70"), (top, "0.730"), (lynx(top), "0.085"), (lynx(0.5), "0.05")]) and lynx(0.2) < 0 < lynx(0.4), says="(a) 0 and 1 stable, 0.3 unstable. (b) Left below 0.3, right up to 1, left above. (c) Wait for 0.4. (d) 0.085 per ten years.")
    kept = lambda x, y: x * x / 2 - y + y**3 / 3  # noqa: E731
    upper = lambda x, y: (1 - y * y, x)  # noqa: E731
    a(4, _kind(_lens(upper, 0, 1)) == "centre?" and _kind(_lens(upper, 0, -1)) == "saddle" and close(kept(*_goes(upper, (0.5, 1), 5)), kept(0.5, 1), abs_=1e-7) and [_kind(_lens(lambda x, y: (y, x - x**3 - 0.5 * y), *p)) for p in ((0, 0), (1, 0))] == ["saddle", "stable spiral"] and [_kind(_lens(lambda x, y: (x - x**3, -y), *p)) for p in ((0, 0), (1, 0))] == ["saddle", "stable node"], says="(a) R, (b) Q, (c) P, (d) S.")
    a(5, _kind([[1, 0], [0, -2]]) == "saddle" and abs(_roots_of(_lens(lambda x, y: (2 * y - 2 * x**3, -2 * x - 2 * y**3), 0, 0))[3] - 2j) < 1e-6 and exp(-50) > 0, says="(a) true, (b) false, (c) false, (d) false, (e) false, (f) true.")

    lake = lambda x, b=0.4: b * x - x * x / (1 + x * x)  # noqa: E731
    pull = lambda x: -0.4 + 2 * x / (1 + x * x) ** 2  # noqa: E731
    edge = max(range(1, 100), key=lambda k: lake(k / 200)) / 200
    a(6, close(lake(0.5), 0) and close(lake(2), 0) and _all([(pull(0), "-0.4"), (pull(0.5), "0.24"), (pull(2), "-0.24"), (lake(0.1), "0.030"), (lake(0.2), "0.042"), (lake(0.22), "0.042"), (lake(0.3), "0.037"), (lake(edge), "0.042"), (edge, "0.22")]) and close(max(x / 100 / (1 + (x / 100) ** 2) for x in range(1, 500)), 0.5), says="(a) 0 and 2 stable, ½ unstable. (b) Up to a = 0.042, then it jumps to green. (c) The green state exists without inflow. (d) b > 0.5, for a while. (e) How slowly it recovers. (In the Dutch lake Veluwe the plants disappeared when there was more than 0.20 milligrams of phosphorus per litre. They came back only below 0.10.)")
    thin, wide = 0.0762**2 / 2, 2.03**2 / 12 + 0.0762**2 / 4
    a(7, _all([(thin, "0.0029"), (wide, "0.345"), (0.345 / 0.0029, "119"), (12 / 119, "0.10"), (119 / 12, "9.9")]), says="(a) A centre, so yes for a stiff body. (b) 119 times as much about the long axis. (c) The energy falls, L stays, and it ends across. (d) About 10 seconds. (e) Flat, like a drum.")
    left = lambda n, c=12000: (300 * n - c) / 1e5  # noqa: E731
    a(8, close(left(40), 0) and left(39) < 0 < left(41) and _all([(ln(2) / (left(60) / 2), "23"), (90000 / (2 * 1e5 * 5.5), "0.082"), (12000 / (2 * 1e5 * 5.5), "0.011")]) and close(left(300, 90000), 0), says="(a) N > 40. (b) Hardly anything, only that swaying dies out slowly. (c) 23 seconds. (d) People stop; a limit cycle. (e) 90,000, a ratio of 8 per cent.")
    ball = lambda x, v: (v, -x - 0.1 * v * abs(v))  # noqa: E731
    peaks, spot = [], [1.0, 0.0]
    for _ in range(5):
        ahead = lambda t, s=spot: _goes(ball, s, t, 600)[1] * (1 if s[0] > 0 else -1) < 0  # noqa: E731
        spot = [_goes(ball, spot, _border(ahead, 2.5, 3.8), 600)[0], 0.0]
        peaks.append(1 / abs(spot[0]))
    lost = [1 - p / q for p, q in zip([1.0, *peaks], peaks)]
    a(9, _all(list(zip(peaks, ("1.134", "1.267", "1.401", "1.534")))) and _all(list(zip([100 * v for v in lost], ("12", "11", "10", "9", "8")))) and close(_area(lambda t: sin(t) ** 3, 0, pi), 4 / 3, abs_=1e-6) and _all([(0.1 * 4 / 3, "0.133"), (1 / (1 + 15 * 0.4 / 3), "0.33"), (1 / 11, "0.09"), (0.867**15, "0.118"), (0.867**75, "0.00002"), (13.3 / 3, "4"), (13.3 / 11, "1")]), says="(a) A centre. (b) and (c) as shown. (d) 0.33 and 0.09, instead of 0.118 and 0.00002. (e) The percentage is not constant.")
    genes = lambda k: lambda x, y: (k / (1 + y * y) - x, k / (1 + x * x) - y)  # noqa: E731
    even = lambda x: _kind(_lens(genes(x * (1 + x * x)), x, x))  # noqa: E731
    a(10, _all([(v, s) for r, t in zip(_lens(genes(2.5), 2, 0.5), (("-1.0", "-1.6"), ("-0.4", "-1.0"))) for v, s in zip(r, t)]) and _kind(_lens(genes(2.5), 2, 0.5)) == "stable node" and even(0.98) == "stable node" and even(1.02) == "saddle" and _same([_goes(genes(2.5), (0.6, 0.7), 60)], [[0.5, 2]], abs_=1e-3), says="(a) as shown. (b) (2, ½) and (½, 2). (c) Stable nodes. (d) a > 2. (e) With a short signal that pushes it across x = y.")

    odd = lambda x, y: (-x + y * y, -x * y - y**3)  # noqa: E731
    sink = lambda x, y: 2 * x * odd(x, y)[0] + 2 * y * odd(x, y)[1]  # noqa: E731
    free = lambda x, v: (v, -sin(x))  # noqa: E731
    a(11, all(close(sink(x, y), -2 * x * x - 2 * y**4, abs_=1e-9) for x in (-2, 0.3, 1.5) for y in (-1.1, 0.4, 2)) and _goes(swing, (0, 1.99), 60)[0] < 1 and _goes(free, (0, 2.01), 12)[0] > pi > max(_goes(free, (0, 1.99), k / 2, 800)[0] for k in range(1, 20)), says="(a) Everything goes to the origin. (b) as shown. (c) v < 2, on the safe side of 2.63. (d) x′ = −x³, y′ = −y³.")
    a(12, _all([(0.6 * omega, "7.54"), (ln(100) / 7.54, "0.61"), (ln(10) / 7.54, "0.31"), (0.1 / exp(7.54 * 0.8), "0.00024"), (math.degrees(0.00024), "0.014")]) and 415 < exp(7.54 * 0.8) < 418, says="(a) ln(1/ε)/λ. (b) 0.61 s, and 0.31 s more. (c) To 0.00024, or 0.014°. (d) It passes two saddles. (e) A saddle.")
    duel = lambda p, q: _roots_of([[-p, -1], [1, -q]])  # noqa: E731
    a(13, all(close(math.hypot(x - h * y, y + h * x) / math.hypot(x, y), root(1 + h * h)) for x, y, h in ((1, 2, 0.1), (-3, 0.5, 0.7))) and all((max(r.real for r in duel(p, q)[2:]) < 0) == (p + q > 0 and p * q > -1) for p in (-2, -0.6, 0, 0.7, 3) for q in (-1.5, -0.2, 0.1, 2)) and close(duel(0, 2)[0] ** 2, 4 * duel(0, 2)[1]), says="(a) J = −H is symmetric, and f falls. (b) They circle for ever. (c) √(1 + h²). (d) T = −(a + b), D = 1 + ab; if a + b > 0 and ab > −1.")

    pull2 = lambda t: 1 / (1 + exp(t))  # noqa: E731
    play = lambda g: lambda x, y: (-y * pull2(x * y), x * pull2(x * y) - g * y)  # noqa: E731
    centre, held = _roots_of(_lens(play(0), 0, 0)), _roots_of(_lens(play(0.3), 0, 0))
    a("circles", abs(centre[3] - 0.5j) < 1e-6 and close(math.hypot(*_goes(play(0), (1, 0.4), 15)), math.hypot(1, 0.4), abs_=1e-7) and _all([(root(1 + 0.01 / 4), "1.00125"), (ln(2) / ln(root(1 + 0.01 / 4)), "555")]), says="It has doubled after ln 2/ln 1.00125 = 555 steps.")
    size = lambda g, h: max(abs(1 + h * r) for r in _roots_of([[0, -0.5], [0.5, -g]])[2:])  # noqa: E731
    a("penalty", _all([(held[0], "-0.3"), (held[1], "0.25")]) and _roots_of(_lens(play(0.98), 0, 0))[3].imag > 0 and abs(_roots_of(_lens(play(1.02), 0, 0))[3].imag) < 1e-9 and all((size(g, h) < 1) == (h < 4 * g) for g in (0.05, 0.2, 0.4) for h in (0.1, 0.3, 0.7, 1.0, 1.5)), says="It is 1 − hγ + h²/4, and this is below 1 if h < 4γ.")
    swapped = _roots_of([[-0.5, 0], [0, 0.5]])
    a("slip", close(swapped[2].real, -0.5) and close(swapped[3].real, 0.5), says="That is a *saddle*, with the eigenvalues ±½, and not a centre.")


# ----- 15.8 nonlinear models -----


def _left(ratio, before=1.0, n=6000):
    """The share that escapes a wave: s = before e^(-R0(before - s)), walked to from 0."""
    s = 0.0
    for _ in range(n):
        s = before * math.exp(-ratio * (before - s))
    return s


def _walked(ratio, first, steps, before=1.0):
    out, s = [], first
    for _ in range(steps):
        s = before * math.exp(-ratio * (before - s))
        out.append(s)
    return out


def _ill(ratio, days, start, end, step=0.05, contacts=None):
    """An epidemic by midpoint steps: a list of (day, s, i)."""
    s, i, out = 1 - start, start, [(0.0, 1 - start, start)]
    for n in range(round(end / step)):
        b = (contacts(n * step, i) if contacts else ratio) / days
        sm, im = s - step * b * s * i / 2, i + step * (b * s - 1 / days) * i / 2
        s, i = s - step * b * sm * im, i + step * (b * sm - 1 / days) * im
        out.append(((n + 1) * step, s, i))
    return out


def _peak(ratio):
    return 1 - (1 + math.log(ratio)) / ratio


@page(S + "nonlinear-models/")
def _(a):
    pi, exp, ln, root = math.pi, math.exp, math.log, math.sqrt
    market = [11.9, 21.4, 22.1, 21.2, 36.4, 27.3, 16.0, 15.9, 14.8, 10.7]
    a("market", _all([(sum(market[1:6]) / 5, "26"), (market[0], "12"), (market[-1], "11")]), says="In the five years from 1915 to 1919 it was 26 per cent on average, and by 1923 it was down to 11 again.")
    sea = lambda h: lambda x, y: (x * (1 - h - 0.12 * y), y * (0.02 * x - 0.3 - h))  # noqa: E731
    a("rest", max(abs(v) for v in (*sea(0.4)(35, 5), *sea(0.1)(20, 7.5))) < 1e-12 and _all([(500 / 40, "12.5"), (750 / 27.5, "27")]), says="- share of the sharks: 7.5/27.5 = 27 per cent.")
    rows = _lens(sea(0.4), 35, 5)
    a("lens", _all([(rows[0][1], "-4.2"), (rows[1][0], "0.1"), (_roots_of(rows)[1], "0.42"), (2 * pi / root(0.42), "9.7")]) and _kind(rows) == "centre?", says="The rows are (0, −4.2) and (0.1, 0).")
    kept = lambda x, y: 0.02 * x - 0.7 * ln(x) + 0.12 * y - 0.6 * ln(y)  # noqa: E731
    a("kept", all(close(kept(*_goes(sea(0.4), s, t)), kept(*s), abs_=1e-6) for s in ((35, 9), (60, 3)) for t in (3, 8)) and kept(35, 5) < min(kept(34, 5), kept(36, 5), kept(35, 4.9), kept(35, 5.1)), says="V = 0.02\\,x - 0.7\\ln x + 0.12\\,y - 0.6\\ln y")
    turn = _border(lambda t: _goes(sea(0.4), (35, 9), t, 1500)[0] > 35, 9.0, 11.0, 24)
    loop = _follow(lambda t, u: [*sea(0.4)(u[0], u[1]), u[0], u[1]], 0, [35.0, 9.0, 0.0, 0.0], turn, 6000)
    a("means", close(loop[2] / turn, 35, abs_=1e-3) and close(loop[3] / turn, 5, abs_=1e-3) and close(loop[1], 9, abs_=1e-3), says="**The average of y is 5, on every loop, large or small.** In the same way the average of x is 35.")
    walk = _walked(2.5, 0, 5)
    a("walk", _all(list(zip(walk, ("0.082", "0.101", "0.106", "0.107", "0.107")))), says="For R₀ = 2.5 from 0: 0.082, 0.101, 0.106, 0.107, 0.107.")
    a("table", _all([(100 * (1 - 1 / r), s) for r, s in zip((1.1, 1.5, 2, 2.5, 4), ("9", "33", "50", "60", "75"))] + [(100 * (1 - _left(r)), s) for r, s in zip((1.1, 1.5, 2, 2.5, 4), ("18", "58", "80", "89", "98"))]), says="| share infected, % | 18 | 58 | 80 | 89 | 98 |")
    plain = _ill(2.5, 10, 1e-4, 300)
    summit = max(plain, key=lambda p: p[2])
    a("peak", _all([(_peak(2.5), "0.233"), (1 + ln(2.5), "1.9163")]) and close(summit[2], _peak(2.5), abs_=1e-3) and close(summit[1], 0.4, abs_=2e-3) and close(plain[-1][1], _left(2.5), abs_=1e-3), says="For R₀ = 2.5 it is 1 − 1.9163/2.5 = 0.233.")

    pest = lambda h, g: lambda x, y: (x * (0.9 - h - 0.3 * y), y * (0.06 * x - 0.6 - g))  # noqa: E731
    a("ex1", all(max(abs(v) for v in pest(h, g)(*p)) < 1e-12 for h, g, p in ((0, 0, (10, 3)), (0.3, 0.3, (15, 2)), (0.3, 0, (10, 2)), (0, 0.3, (15, 3)))) and close((0.6 + 0.9) / 0.06, 25), says="Up to h = 0.9 it makes things worse, with $$x^*$$ up to 25.")
    grow = ln(225 / 3) / 4
    a("ex2", _all([(grow, "1.08"), (24 * ln(2) / 1.08, "15"), (1.48 / 0.4, "3.7"), (763 / 3.7, "206"), (_peak(3.7), "0.376"), (763 * 0.376, "287"), (763 * _left(3.7), "21"), (763 * (1 - 1 / 3.7), "557")]) and _all(list(zip(_walked(3.7, 0, 4), ("0.0247", "0.0271", "0.0273", "0.0274")))), says="(b) At 206; 287 at the peak, and the table has 298. (c) About 21.")
    began = []

    def council(day, ill):
        if ill >= 0.01 and not began:
            began.append(day)
        return 0.5 if began and day < began[0] + 56 else 2.5

    closed = _ill(2.5, 10, 1e-4, 320, contacts=council)
    opened = began[0] + 56
    left = min(closed, key=lambda p: abs(p[0] - opened))
    back = next(p[0] for p in closed if p[0] > opened and p[2] > 0.01) - opened
    a("ex3", 55 < 1e5 * left[2] < 65 and rounds_to(left[1], "0.97") and rounds_to(0.1 * (2.5 * left[1] - 1), "0.14") and 19 < back < 22 and rounds_to(100 * (1 - closed[-1][1]), "89"), says="After 20 days it is back at 1,000, and in the end nearly 89 per cent have had it, as if nothing had been done.")
    mild = -ln(0.4) / 0.6
    gentle = _ill(mild, 10, 1e-4, 700, step=0.1)
    a("mild", _all([(mild, "1.53"), (100 * (1 - mild / 2.5), "39"), (100 * max(p[2] for p in gentle), "6.8"), (gentle[-1][1], "0.40"), (100 * _peak(2.5), "23")]), says="At the peak 6.8 per cent are ill at the same time, instead of 23.")
    a("units", _all([(1.48 / 763, "0.0019")]) and 460 < 0.0019 * 1e5 / 0.4 < 500, says="Whoever puts this into a town of 100,000 gets an R₀ of nearly 500.")

    simple = lambda x, y: (x * (2 - y), y * (x - 3))  # noqa: E731
    store = lambda x, y: x - 3 * ln(x) + y - 2 * ln(y)  # noqa: E731
    a(1, _roots_of(_lens(simple, 3, 2))[1] > 5.99 and rounds_to(2 * pi / root(6), "2.57") and close(store(*_goes(simple, (4, 1), 2)), store(4, 1), abs_=1e-7) and [simple(*p) for p in ((3, 1), (5, 2), (3, 4), (1, 2))] == [(3, 0), (0, 4), (-6, 0), (0, -4)], says="(a) (3, 2), T = 0, D = 6. (b) V = x − 3 ln x + y − 2 ln y. (c) 3 and 2; 2.57. (d) Right, up, left, down.")
    a(2, _all([(0.6 / 0.2, "3.0"), (ln(2) / 0.4, "1.7"), (200 / 3, "67"), (6 * (ln(2) / 3 + 1 / 6), "2.4"), (100 * (1 - _left(1.25)), "37"), (_left(1.25), "0.629"), (sum(200 * 0.9**k for k in range(400)), "2000")]), says="(a) 3; 0.4 a day; 1.7 days; 67 per cent. (b) 2.4. (c) 37 per cent. (d) 2,000.")
    a(3, _all(list(zip(_walked(3, 0, 5), ("0.0498", "0.0578", "0.0592", "0.0595", "0.0595")))) and _all([(100 * (1 - _left(1.05)), "9.4"), (10 / 1.1025, "9.1"), (100 * (1 - _left(1.1)), "17.6"), (100 * (1 - _left(4)), "98.0"), (100 * (1 - _left(5)), "99.3")]) and _left(0.9) > 0.9999, says="(a) 0.0595. (b) Nobody infected; the only one for R₀ ≤ 1. (c) z ≈ 2ε. (d) 8 more, and one more.")
    a(4, _all([(0.15 / 0.1, "1.5"), (0.3 / 0.2, "1.5"), (0.3 / 0.5, "0.6"), (ln(2) / 0.1, "7"), (ln(2) / 0.05, "14")]), says="R = 1.5, 1.5, 1.5, 0.6; growth 0.05, 0.1, 0.05, −0.2. Only (d) stops it; of the others (a) and (c) slow it down more.")
    a(5, close(0.12 * 1 - 0.6 * ln(1), 0.12 * 14.35 - 0.6 * ln(14.35), abs_=0.01) and 98 < 2 * 80, says="(a) false, (b) false, (c) false, (d) false, (e) false, (f) true.")

    flies = lambda m, b=0.02, c=0.01, mu=0.1: lambda x, y: (m * b * y * (1 - x) - 0.01 * x, c * x * (1 - y) - mu * y)  # noqa: E731
    stay = lambda m: (m * 0.0002 - 0.001) / (0.01 * (m * 0.02 + 0.01))  # noqa: E731
    dies = lambda f: _kind(_lens(f, 0, 0)) != "saddle"  # noqa: E731
    a(6, _all([(stay(10), "0.48"), (stay(6), "0.15"), (100 * 0.00476 / 0.10476, "4.5")]) and close(_goes(flies(10), (0.1, 0), 3000)[0], stay(10), abs_=1e-4) and dies(flies(4.9)) and not dies(flies(5.1)) and dies(flies(9.9, mu=0.2)) and not dies(flies(10.1, mu=0.2)) and dies(flies(19.9, b=0.01, c=0.005)) and not dies(flies(20.1, b=0.01, c=0.005)), says="(a) m > 5. (b) 48 per cent. (c) 15 per cent, and none. (d) Not at all (but m is halved), by 2, by 4. (e) They are one mosquito per person away from the end.")
    a(7, _all([(100 * (1 - 1 / 15), "93.3"), (15 * 0.05, "0.75"), (500 * (0.2 - _left(15, 0.2)), "94")]) and _all(list(zip(_walked(15, 0, 4, 0.2), ("0.0100", "0.0116", "0.0118", "0.0119")))), says="(a) 93.3 per cent; yes, on average. (b) 3. (c) About 94. (d) The places below the threshold.")
    boats = lambda price, cost: (cost / price, 0.5 * (1 - cost / price))  # noqa: E731
    a(8, _all([(boats(10, 4)[0], "0.4"), (boats(10, 4)[1], "0.3"), (math.prod(boats(10, 4)), "0.12"), (boats(10, 2)[1], "0.4"), (math.prod(boats(10, 2)), "0.08"), (math.prod(boats(20, 4)), "0.08"), (math.prod(boats(10, 5)), "0.125")]) and max(0.5 * x / 100 * (1 - x / 100) for x in range(101)) == 0.125 and _kind(_lens(lambda x, y: (0.5 * x * (1 - x) - x * y, y * (10 * x - 4)), 0.4, 0.3)).startswith("stable"), says="(a) x = 0.4, B = 0.3, catch 0.12. (b) 0.2, 0.4, 0.08. (c) As in (b). (d) 0.125 at x = 0.5, fee 1. (e) Nothing over the costs.")
    tank = lambda flow, inlet: lambda b, s: (b * (4 * s / (s + 100) - flow), flow * (inlet - s) - 4 * s / (s + 100) * b)  # noqa: E731
    a(9, _all([(_goes(tank(1, 300), (10, 300), 40)[1], "33"), (_goes(tank(2, 300), (10, 300), 60)[1], "100"), (_goes(tank(1, 600), (10, 300), 40)[1], "33"), (4 * 300 / 400, "3.0"), (exp(-3), "0.05")]) and _goes(tank(4, 300), (260, 33), 3)[0] < 0.05 * 260, says="(a) 33 and 100. (b) It stays the same. (c) D < 3. (d) At most 5 per cent; more than 1.5 days. (e) The D in b′.")
    birth, heal = 1 / 70, 26.0
    child = _lens(lambda s, i: (birth - 390 * s * i - birth * s, 390 * s * i - heal * i), 1 / 15, birth / heal * 14 / 15, 1e-7)
    a(10, _all([(birth / heal * 14 / 15, "0.000513"), (_roots_of(child)[0], "-0.214"), (_roots_of(child)[1], "5.2"), (2 * pi / root(5.2), "2.76"), (exp(-0.107 * 2.76), "0.74"), (birth * heal * 3.5, "1.3"), (2 * pi / root(1.3), "5.5")]) and _kind(child) == "stable spiral", says="(a) 1/15 and 0.000513, about 513 people. (b) T = −0.214, D = 5.2, stable spiral. (c) 2.76 years, 0.74. (d) The school year pushes it. (e) 5.5 years.")

    lake = lambda h: lambda x, y: (x * (3 - h - x - y), y * (x - 1 - h))  # noqa: E731
    fall = lambda x, y: (1 - 1 / x) * lake(0)(x, y)[0] + (1 - 2 / y) * lake(0)(x, y)[1]  # noqa: E731
    a(11, all(close(fall(x, y), -((x - 1) ** 2), abs_=1e-9) for x in (0.2, 1.7, 5) for y in (0.3, 2, 4)) and _same([_goes(lake(0), (4, 0.1), 60)], [[1, 2]], abs_=1e-5) and _same([_goes(lake(0.4), (4, 0.1), 80)], [[1.4, 1.2]], abs_=1e-4) and _goes(lake(1.2), (1, 1), 100)[1] < 1e-3 and rounds_to(_goes(lake(1.2), (1, 1), 100)[0], "1.8"), says="(a) as shown. (b) V falls until x = 1 and y = 2. (c) (1 + h, 2 − 2h); yes. (d) 1 for the sharks, 3 for the food fish.")
    z, seen = 1.0, []
    for _ in range(40):
        z = 1.25 * (0.6 * (1 - exp(-3 * z)) + 0.4 * (1 - exp(-z / 2)))
        seen.append(z)
    a(12, _all(list(zip(seen, ("0.91", "0.88", "0.88", "0.87", "0.87")))) and _all([(exp(-3 * 0.872), "0.073"), (exp(-0.436), "0.647"), (0.2 * 0.927 + 0.8 * 0.353, "0.47"), (1.25 * (0.2 * 9 + 0.8 * 0.25), "2.5"), (1.25 * 0.2, "0.25"), (0.8 * 2.5, "2.0")]) and close((1 - 2.5 / 1e6) ** (0.3 * 1e6), exp(-0.75), rel=1e-5), says="(a) $$(1 - R_0/N)^{zN} \\to e^{-R_0z}$$. (b) The same end. (c) 1.25. (d) 47 per cent. (e) The active ones.")
    a(13, _all([(_peak(1.5), "0.063"), (_peak(1.4), "0.045"), (_peak(1.1), "0.0043"), (0.233 / 0.063, "3.7"), (89 / 58, "1.5")]) and close(_peak(1.001) / 0.001**2, 0.5, rel=2e-3), says="(a) 6 per cent. (b) 1.5 no, 1.4 yes. (c) A quarter; half. (d) 3.7 and 1.5. (e) Three times.")

    a("gossip", _all([(_left(2), "0.203"), (_left(3), "0.0595"), (_left(4), "0.0198")]), says="For k = 1 it is 0.203, for k = 2 it is 0.0595. Both sentences are right.")
    news = lambda k: lambda s, i: (-s * i, s * i - (1 - s) * i / k)  # noqa: E731
    path = lambda k, s: (k + 1) / k * (1 - s) + ln(s) / k  # noqa: E731
    ends = _follow(lambda t, u: [*news(2)(u[0], u[1]), u[1]], 0, [0.9999, 0.0001, 0.0], 60, 6000)
    mid = _goes(news(2), (0.9999, 0.0001), 10)
    a("calls", close(ends[0], exp(-ends[2]), rel=1e-3) and close(ends[0], _left(3), rel=2e-2) and close(mid[1], path(2, mid[0]), abs_=1e-3), says="Integrate: ln s goes from 0 to $$\\ln s_{\\infty}$$, and this is −m.")
    ten = [(0.18, 1.7), (0.037, 3.3), (0.011, 4.5), (0.0036, 5.6), (0.0012, 6.7), (0.96, 0.04), (0.20, 1.6), (0.060, 2.8), (0.021, 3.9), (0.008, 4.9)]
    a("ten rows", all(abs(ln(s) + m) < 0.08 for s, m in ten), says="Here it fits in all ten rows.")


# ----- 15.9 solving by steps -----


def _walked_by(how, rule, t, y, end, n):
    """n equal steps of a method for a number or a list."""
    many = isinstance(y, (list, tuple))
    state = list(y) if many else [y]
    ask = (lambda t, s: list(rule(t, s))) if many else (lambda t, s: [rule(t, s[0])])
    move = lambda s, h, k: [a + h * b for a, b in zip(s, k)]  # noqa: E731
    h = (end - t) / n
    for _ in range(n):
        a = ask(t, state)
        if how == "euler":
            state = move(state, h, a)
        elif how == "middle":
            state = move(state, h, ask(t + h / 2, move(state, h / 2, a)))
        else:
            b = ask(t + h / 2, move(state, h / 2, a))
            c = ask(t + h / 2, move(state, h / 2, b))
            d = ask(t + h, move(state, h, c))
            state = [s + h / 6 * (p + 2 * q + 2 * r + w) for s, p, q, r, w in zip(state, a, b, c, d)]
        t += h
    return state if many else state[0]


def _questions(rule, t, y, h):
    """The four rates of one Runge-Kutta step."""
    a = rule(t, y)
    b = rule(t + h / 2, y + h / 2 * a)
    c = rule(t + h / 2, y + h / 2 * b)
    return a, b, c, rule(t + h, y + h * c)


@page(S + "solving-by-steps/")
def _(a):
    pi, exp, ln, root = math.pi, math.exp, math.log, math.sqrt
    fall = lambda t, r: -8.9 / root(abs(r)) if r else 0.0  # noqa: E731
    truth = lambda t: (27 - 13.35 * t) ** (2 / 3)  # noqa: E731
    a("fall", _all([(root(8) * pi, "8.9"), (truth(1), "5.712"), (27 / 13.35, "2.02"), (8.9 / 3, "2.967")]) and close(_follow(fall, 0, 9.0, 1), truth(1), abs_=1e-9), says="$$r(1) = 13.65^{2/3} = 5.712$$")
    a("euler", _all([(_walked_by("euler", fall, 0, 9, k, k), s) for k, s in ((1, "6.033"), (2, "2.410"), (3, "-3.32"))]), says="6.033, then 2.410, then −3.32.")
    a("middle", _all([(9 - 2.967 / 2, "7.517"), (_walked_by("middle", fall, 0, 9, 1, 1), "5.754"), (8.9 / root(7.517), "3.246")]), says="9 - 3.246 = 5.754")
    asked = _questions(fall, 0, 9, 1)
    a("rk", _all([(-v, s) for v, s in zip(asked, ("2.967", "3.246", "3.277", "3.720"))] + [(_walked_by("rk", fall, 0, 9, 1, 1), "5.7112"), (truth(1), "5.7116")]), says="r = 5.7112. The truth is 5.7116.")
    table = {"euler": ("0.32", "0.18", "0.098", "0.051"), "middle": ("0.042", "0.013", "0.0034", "0.0009"), "rk": ("0.0004", "0.00003", "0.000003")}
    a("halving", all(rounds_to(abs(_walked_by(how, fall, 0, 9, 1, n) - truth(1)), s) for how, row in table.items() for n, s in zip((1, 2, 4, 8), row)) and _all([(1000 ** 0.5, "32"), (1000 ** 0.25, "6")]), says="| 4 | 0.098 | 0.0034 | 0.000003 |")
    a("twice", _all([(5.754 - 5.724, "0.030"), (5.724 - 0.030 / 3, "5.714"), (_walked_by("middle", fall, 0, 9, 1, 2), "5.724")]), says="So the truth should be near 5.724 − 0.010 = 5.714.")
    a("clock", _all([(9 / 2.967 / 4 * 365.25, "277")]) and 0.05 ** 1.5 / 8.9 / 4 * 365.25 * 24 < 3, says="so 277 days. At r = 0.05 it is less than 3 hours.")
    grow = lambda z: 1 + z + z * z / 2 + z**3 / 6 + z**4 / 24  # noqa: E731
    a("limits", close(_border(lambda z: grow(-z) <= 1, 2.0, 3.5), 2.785, abs_=5e-4) and close(1 - 2.5, -1.5) and _all([(1 / 4**2, "0.06"), (1 / 4**3, "0.02")]) and _all([(grow(1), "2.7083")]), says="for Runge-Kutta it is 2.785 clocks")

    def planet(first, n):
        x, y, u, v = 1.0, 0.0, 0.0, 1.0
        out = [(x, y, 1.0, 1.0)]
        for _ in range(n):
            r3 = math.hypot(x, y) ** 3
            p, q = -x / r3 / 2, -y / r3 / 2
            if first:
                u, v = u + p, v + q
                x, y = x + u / 2, y + v / 2
            else:
                x, y = x + u / 2, y + v / 2
                u, v = u + p, v + q
            out.append((x, y, math.hypot(x, y), x * v - y * u))
        return out

    away, stay = planet(False, 5), planet(True, 5000)
    a("planet", _all([(p[2], s) for p, s in zip(away[1:], ("1.118", "1.25", "1.447", "1.705", "2.007"))] + [(p[2], s) for p, s in zip(stay[1:], ("0.901", "0.864", "0.910", "1.013", "1.131"))]) and rounds_to(max(p[2] for p in stay), "1.385") and all(close(p[3], 1, abs_=1e-9) for p in stay) and all(p[3] < q[3] for p, q in zip(away, away[1:])), says="So the area is *exactly* the same in every step, however long the steps are.")

    ice = lambda t, x: 6 * (10 - 3 * t) / (x + 11) - 0.2  # noqa: E731
    long, short = _walked_by("middle", ice, 0, 4, 3, 1), _walked_by("middle", ice, 0, 4, 3, 2)
    thick = [_follow(ice, 0, 4.0, d / 20) for d in range(40, 68)]
    a("ex1", _all([(long, "8.18"), (short, "8.79"), (8.79 + 0.2, "8.99"), (_follow(ice, 0, 4.0, 3), "9.02"), (max(thick), "9.03"), (_walked_by("euler", ice, 0, 4, 3, 3), "10.8"), (_walked_by("euler", ice, 0, 4, 3, 6), "9.87")]), says="The best estimate is 8.79 + 0.20 = 8.99.")
    bulb, square = lambda t, u: 10 * (1 / u - u**4), lambda t, w: 20 * (1 - w**2.5)
    row = [root(_walked_by("euler", square, 0, 0.01, 0.01 * k, k)) for k in range(1, 6)]
    a("ex2", _all([(bulb(0, 0.1), "100"), (bulb(0, 0.5), "19.4"), (_walked_by("euler", bulb, 0, 0.1, 0.01, 1), "1.1"), (_walked_by("euler", bulb, 0, 0.1, 0.02, 2), "1.044"), (_follow(bulb, 0, 0.1, 0.01, 4000), "0.457"), (root(_follow(square, 0, 0.01, 0.05)), "0.895"), (root(_walked_by("middle", square, 0, 0.01, 0.05, 5)), "0.894"), (root(_follow(square, 0, 0.01, 0.051)), "0.90")]) and _all(list(zip(row, ("0.458", "0.637", "0.765", "0.856", "0.917")))), says="(c) w′ = 20(1 − $$w^{2.5}$$); u = 0.458.")
    a("ex3", close(grow(-3), 1.375) and _all([(0.5 * 2**10, "512"), (0.5 * 1.375**10, "12"), (0.5 * 1.375**30 / 1000, "7"), (365 * 24 * 20 / 1000, "175")]) and close(1 - 30 / 15, -1) and close(1 - 30 / 20, -0.5), says="With Runge-Kutta it becomes 0.5 · 1.375¹⁰ = 12 degrees.")

    line = lambda t, y: y - t  # noqa: E731
    a(1, close(_walked_by("euler", line, 0, 2, 1, 1), 4) and close(_walked_by("euler", line, 0, 2, 1, 2), 4.25) and close(_walked_by("middle", line, 0, 2, 1, 1), 4.5) and rounds_to(_walked_by("rk", line, 0, 2, 1, 1), "4.7083") and rounds_to(_follow(line, 0, 2.0, 1), "4.7183"), says="(a) 4 and 4.25. (b) 4.5. (c) 4.7083. (d) 4.7183.")
    a(2, _all([(0.0205 / 1e-6 * 40, "820000"), (40 * root(780) / 10, "112"), (40 * 200**0.25, "150")]) and 0.0031 < 0.0205 < 0.05, says="(a) 1, 2, 4. (b) 820,000; 1,120; 150. (c) B. (d) A miss that has nothing to do with the steps.")
    a(3, _all([((1 - 3) ** 3, "-8"), ((1 - 1.6) ** 3, "-0.216")]) and all((abs(1 - 4 * h) < 1) == (h < 0.5) == (1 - 4 * h + 8 * h * h < 1) for h in (0.1, 0.3, 0.49, 0.51, 0.9)), says="(a) As above. (b) h < 0.5, h < 0.5, all h. (c) −8 and −0.216. (d) h < 0.25.")
    old, new = [(1, 0)], [(1, 0)]
    for _ in range(6):
        x, v = old[-1]
        old.append((x + v, v - x))
        x, v = new[-1]
        new.append((x + v - x, v - x))
    a(4, old == [(1, 0), (1, -1), (0, -2), (-2, -2), (-4, 0), (-4, 4), (0, 8)] and new == [(1, 0), (0, -1), (-1, -1), (-1, 0), (0, 1), (1, 1), (1, 0)], says="(a) It ends at (0, 8). (b) It is back at (1, 0). (c) 6, instead of 6.28. (d) 2.")
    a(5, close(_walked_by("middle", lambda t, y: 2 * t, 1, 1, 3, 1), 9) and _all([(exp(-3), "0.05")]) and close(1 / 4, 0.25), says="(a) false, (b) false, (c) true, (d) false, (e) true, (f) false.")

    a(6, _all([((10 / 9) ** 30, "23.6"), (4**5 / 100, "10")]) and close(16 + 4.25 * -4 + 1, 0) and close((1 / 8) ** 2 * 400, 6.25), says="(a) as shown. (b) 23.6 times. (c) as shown. (d) r = −4: it explodes. (e) Steps of a fixed length.")
    late = lambda h: h / 2 + 1e-7 / h  # noqa: E731
    a(7, _all([(0.3433 / 3.6e6, "0.000000095"), (687 / 343.3, "2.00"), (root(3.6e6) / 100, "19"), (1900 * 0.000000095 * 2000, "0.36"), (root(2e-7), "0.00045"), (late(root(2e-7)), "0.00045"), (late(1e-4), "0.00105")]) and all(late(root(2e-7)) < late(h) for h in (3e-4, 4e-4, 5e-4, 1e-3)), says="(a) About one ten-millionth of a second. (b) 2,000 m/s. (c) Less than half a metre. (d) h = 0.00045, miss 0.00045.")
    pump = lambda t, y: 6.0 if t < 1.25 else 0.0  # noqa: E731
    a(8, all(close(_walked_by("rk", pump, 0, 0, 2, n), v) for n, v in ((1, 10), (2, 7), (4, 6.5))), says="(a) 7.5 m³. (b) 10, 7 and 6.5. (c) No order at all. (d) Let a step end at 1.25. (e) Search for the moment.")
    level = lambda t, s: -100 * s / (s + 500)  # noqa: E731
    both = _follow(lambda t, u: (-u[0] * (1 - u[1]) + 400 * u[1], u[0] * (1 - u[1]) - 500 * u[1]), 0, [1000.0, 0.0], 5, 40000)
    a(9, close(_walked_by("middle", level, 0, 1000, 5, 1), 687.5) and _all([(500 * ln(1000 / 687.5) + 312.5, "499.85")]) and 15 / (2 / 1500) > 11000 and close(both[0], _follow(level, 0, 1000.0, 5), abs_=1.0), says="(a) 1/1,500 s; h < 0.0013 s; 11,000 steps. (b) s′ = −100s/(s + 500). (c) 687.5. (d) 499.85 of 500. (e) At the very start, or with much enzyme.")
    a(10, close((41200 - 37000) / (37000 - 35950), 4) and close(35950 - 1050 / 3, 35600) and close(35600 + 16 * 350, 41200), says="(a) 2. (b) 35,600 km; 350 km. (c) 29,000 to 42,500 km, no hit. (d) Better observations.")
    h = 2 * pi / 60
    fair = (1 + 1j * h / 2) / (1 - 1j * h / 2)
    a(11, _all([((1 + h * h) ** 30, "1.387"), ((1 + h * h) ** -30, "0.721"), (math.degrees(60 * (h - cmath.phase(fair))), "0.33")]) and close(abs(fair), 1), says="(a) √(1 + h²) and its reciprocal. (b) 1.387 and 0.721. (c) Length 1. (d) 0.33 degrees behind. (e) It is calm, but it swings.")
    hold = lambda h, x, v: x * x - h * x * v + v * v  # noqa: E731
    a(12, all(close(hold(h, x + h * (v - h * x), v - h * x), hold(h, x, v), abs_=1e-9) for h in (0.3, 1, 2, 2.5) for x, v in ((1, 0), (0.4, -1.3))) and _all([(2 * pi / (2 * math.asin(0.05)), "62.81"), (20 * pi, "62.83"), (2 * math.asin(0.05), "0.100042")]), says="(a) as shown. (b) Ellipse, lines, hyperbola. (c) sin(θ/2) = h/2. (d) 6; 62.81 instead of 62.83.")
    a(13, close(1.625 + 0.5 * (1.5 * 1.625 - 0.5), 2.59375) and _all([(_walked_by("middle", lambda t, y: y, 0, 1, 1, 2), "2.641"), (1.5**2, "2.25")]) and close(1 - 1 * (1.5 * 1 - 0.5 * -1), -1), says="(a) as shown. (b) One; order 2. (c) 2.594. (d) One clock. (e) The start, and every change of the step.")

    a("ddim", _all([(4 / 3 - 0.8 * (4 / 3 - 3 / 4) * 0.5, "1.1"), (4 / 3 - 0.8 * (4 / 3 - 3 / 4) * 0.8, "0.96"), (4 / 3 - 3 / 4, "0.5833")]), says="1.3333 − 0.8 · 0.5833 · 0.8 = 1.3333 − 0.3733 = 0.96")
    share = lambda t: exp(-4.975 * t * t - 0.05 * t)  # noqa: E731
    a("rest of the noise", rounds_to(root(1 - share(0.001) ** 2), "0.01"), says="At 0.001 there is still a noise of σ = 0.01 in the picture")


# ----- 15.10 partial differential equations -----


def _lacks(x, clocks, terms=120):
    """Share still missing at the place x (0 to 1), after so many clocks of the slowest shape, if 1 was missing everywhere."""
    return sum(4 / (math.pi * n) * math.sin(n * math.pi * x) * math.exp(-n * n * clocks) for n in range(1, 2 * terms, 2))


def _round_of(row, r):
    """One round in slices with held ends."""
    return [row[0]] + [row[i] + r * (row[i - 1] + row[i + 1] - 2 * row[i]) for i in range(1, len(row) - 1)] + [row[-1]]


def _bends(u, x, t, h=1e-3):
    """u_t and u_xx of a function u(x, t), by small steps."""
    return (u(x, t + h) - u(x, t - h)) / (2 * h), (u(x + h, t) - 2 * u(x, t) + u(x - h, t)) / (h * h)


def _where(fn, lo, hi):
    """Where fn, rising or falling, passes 0."""
    up = fn(hi) > fn(lo)
    for _ in range(90):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if (fn(m) > 0) == up else (m, hi)
    return (lo + hi) / 2


@page(S + "partial-differential-equations/")
def _(a):
    pi, exp, ln, root, sin, cos = math.pi, math.exp, math.log, math.sqrt, math.sin, math.cos
    clock = 36 / (pi**2 * 5) * 60  # minutes, thin roast
    middle = lambda minutes, thick=6: 80 - 70 * _lacks(0.5, minutes / (clock * (thick / 6) ** 2))  # noqa: E731
    a("problem", rounds_to(middle(65.4), "60") and rounds_to(middle(130, 12), "38") and close(middle(261.6, 12), 60, abs_=0.05), says="in the middle it has 38 degrees")
    row, seen = [80.0] + [10.0] * 5 + [80.0], {}
    for k in range(12):
        seen[6 * k] = row
        row = _round_of(row, 0.5)
    a("table", all(_all(list(zip(seen[m][1:4], v))) for m, v in ((6, ("45", "10", "10")), (12, ("45", "27.5", "10")), (24, ("53.8", "40.6", "27.5")), (30, ("60.3", "40.6", "40.6")), (60, ("68.9", "63.4", "57.9")), (66, ("71.7", "63.4", "63.4")))), says="| 60 | 80 | 68.9 | 63.4 | 57.9 |")
    a("clocks", _all([(clock, "43.8"), (clock / 4, "10.9"), (clock / 9, "4.9"), (clock / 25, "1.8")]), says="| clock in minutes | 43.8 | 10.9 | 4.9 | 1.8 |")
    a("recipe", _all([(280 / pi, "89.1"), (280 / pi / 20, "4.456"), (43.8 * ln(4.455), "65.4"), (4 * clock, "175"), (4 * clock * ln(280 / pi / 20), "262")]) and 280 / pi / 3 * exp(-9 * 60 / clock) < 0.001, says="= 65.4 \\text{ minutes}")
    a("smell", close(500**2 / 0.2, 1250000) and rounds_to(1250000 / 86400, "14"), says="= 1{,}250{,}000 \\text{ s}")
    share = lambda m: 2 * sum(sin(m * pi * (k + 0.5) / 4000) for k in range(4000)) / 4000  # noqa: E731
    a("shares", close(share(1), 4 / pi, rel=1e-5) and abs(share(2)) < 1e-9 and close(share(5), 4 / (5 * pi), rel=1e-5), says="$$b_m$$ = 4/(mπ)")
    bell = lambda x, t, D=0.7: exp(-x * x / (4 * D * t)) / root(4 * pi * D * t)  # noqa: E731
    t1, x2 = _bends(bell, 0.8, 1.3)
    frost = -10 + 40 * _area(lambda s: exp(-s * s / (0.2 * 30)) / root(pi * 0.2 * 30), 0, 1.2)
    a("bell and frost", close(t1, 0.7 * x2, rel=1e-4) and close(frost, -10 + 20 * math.erf(1.2 / root(0.2 * 30)), rel=1e-6), says="with D = 0.05 square metres per day the root there is √(0.2t)")
    tone = lambda n, q: 2 / (pi**2 * q * (1 - q)) * sin(n * pi * q) / n**2  # noqa: E731
    form = lambda x, q: x / q if x < q else (1 - x) / (1 - q)  # noqa: E731
    byhand = 2 * _area(lambda x: form(x, 0.2) * sin(3 * pi * x), 0, 1)
    a("string", close(byhand, tone(3, 0.2), rel=1e-5) and _all([(tone(2, 0.2) / tone(1, 0.2), "0.40"), (tone(3, 0.2) / tone(1, 0.2), "0.18"), (tone(4, 0.2) / tone(1, 0.2), "0.06"), (tone(3, 0.5) / tone(1, 0.5), "-0.11"), (tone(5, 0.5) / tone(1, 0.5), "0.04")]) and close(2 * 0.65 * 110, 143), says="| p = ⅕ | 1 | 0.40 | 0.18 | 0.06 | 0 |")
    dry = 50 / ln(40 / pi)
    cement = 4 * 25 / (pi**2 * dry)
    a("floor", _all([(dry, "19.65"), (cement, "0.516"), (50 * 1.5**2, "112.5"), (dry * ln(8 / pi**2 / 0.5), "9.5"), (8 / pi**2, "0.811")]) and close(4 * 7.5**2 / (pi**2 * cement) * ln(40 / pi), 112.5), says="**Answer:** (a) $$u_x = 0$$. (b) k = π/(2L), 3π/(2L), …, and 4L²/(π²D). (c) 0.516 cm² per day. (d) 112.5 and 200 days, against 100 and 150. (e) After 9.5 days.")
    row = [80.0] + [10.0] * 11 + [80.0]
    wild = [row]
    for _ in range(4):
        wild.append(_round_of(wild[-1], 2))
    calm = row
    for _ in range(16):
        calm = _round_of(calm, 0.5)
    a("explosion", wild[4][1:5] == [-7270.0, 8410.0, -4470.0, 1130.0] and wild[1][1] == 150 and rounds_to(calm[6], "30.1") and rounds_to(middle(24), "28.7"), says="| 24 | 80 | −7,270 | 8,410 | −4,470 | 1,130 |")
    rod = [20.0, 26, 32, 38, 36, 30, 30, 24]
    a(1, _round_of(rod, 0.25)[1:7] == [26, 32, 36, 35, 31.5, 28.5] and 38 + 0.75 * -8 == 32, says="(a) 6 gets warmer, 4, 5 and 7 colder, 2 and 3 stay. (b) 26, 32, 36, 35, 31.5, 28.5. (c) As much comes in as goes out. (d) r is larger than ½.")
    D = 0.7
    tries = [lambda x, t: x * x + 2 * D * t, lambda x, t: x**3 + 6 * D * x * t, lambda x, t: exp(-x + D * t), lambda x, t: exp(-9 * D * t) * sin(3 * x)]
    a(2, all(close(p, D * q, rel=1e-4) for p, q in (_bends(u, 0.4, 0.3) for u in tries)), says="(a) 2D. (b) 6D. (c) D. (d) 9D. (e) No. The wave equation with c = a.")
    a(3, _all([((1400 / 60) ** (2 / 3) * 10, "82"), (0.2 ** (2 / 3) * 10, "3.4"), (14000 / 60, "233"), (1400 / 60, "23.3")]), says="(a) 82 and 3.4 minutes. (b) 233 and 2 minutes. (c) The three problems are the same up to the units. (d) The thickness.")
    slow = 1600 / (pi**2 * 1.1)
    bar = lambda t: 60 * exp(-t / slow) - 20 * exp(-9 * t / slow)  # noqa: E731
    best = slow * ln(3) / 8
    a(4, _all([(slow, "147.4"), (slow / 9, "16.4"), (bar(0), "40"), (bar(30), "45.75"), (best, "20.2"), (bar(best), "46.5"), (80 * root(0.5), "56.6")]) and bar(best) > max(bar(best - 1), bar(best + 1)), says="(a) 147.4 s and 16.4 s. (b) 40 and 45.75 degrees. (c) After 20.2 s, 46.5 degrees. (d) The middle is a hollow between two warmer hills. No.")
    ink = 100 / (pi**2 * 5e-6)
    far = lambda t: 1 + 2 * sum((-1) ** n * exp(-n * n * t / ink) for n in range(1, 60))  # noqa: E731
    a(5, _all([(ink / 86400, "23.5"), (_where(lambda t: far(t) - 0.9, 0.5 * ink, 9 * ink) / 86400, "70"), (ink * 1e-6 * ln(20), "6")]), says="(a) $$c_x = 0$$, and cos(nπx/L). (b) n = 0, the mean, for no ink is lost. (c) 23.5 days. (d) After 70 days. (e) About 6 seconds.")
    a(6, _all([(ln(0.79 / 0.08) / ln(498 / 83), "1.28"), (ln(1.42 / 0.79) / ln(1020 / 498), "0.82"), (36 / 5, "7.2")]), says="(a) The heat equation with D = 1/(ρκ). (b) 36 times as slow, 7.2 minutes for a word. (c) D grows by 36, the speed stays, the copper grows by 36. (d) 1.28 and 0.82. (e) Batteries and instruments were not the same, and the coils have a delay that is not in the law.")
    hay = 0.016
    heap = lambda x, L: 2 * x * (L - x) / (2 * hay)  # noqa: E731
    a(7, _all([(heap(0.5, 1), "16"), (heap(1, 2), "63"), (heap(1.5, 3), "141"), (1 / (pi**2 * hay), "6"), (4 / (pi**2 * hay), "25"), (9 / (pi**2 * hay), "57"), (pi * root(hay / 0.06), "1.62")]), says="(a) $$u_t = Du_{xx} + q$$. (b) q x(L − x)/(2D), and 16, 63, 141 degrees. (c) 6, 25 and 57 days. (d) With the rate 0.06 − Dπ²/L², and there is no rest above 1.62 m. (e) A week is far too short for a clock of 57 days.")
    r, W = 0.5, 100.0
    crowd = lambda t: _where(lambda x: r * t - x * x / (4 * W * t) - ln(root(4 * pi * W * t)) - ln(1e-4), 1, 1e6)  # noqa: E731
    a(8, _all([(2 * root(0.2 * 51), "6.4"), (2 * root(1.1 * 230), "31.8"), (root(200), "14"), (root(800), "28"), (root(5000), "71"), (4 * 2 * root(50), "57"), (25 * 2 * root(50), "354")]) and close(crowd(2001) - crowd(2000), 2 * root(50), rel=0.01), says="(a) By the product rule. (b) x²/(4Dt) ≈ rt. (c) Between 6.4 and 31.8 km a year, and the maps agree. (d) 14, 28, 71 km against 14, 57, 354 km. (e) To a quarter.")
    g = 9.81
    deep, flat = 49000 / root(g * 172) / 60, 23300 / root(g * 41) / 60
    a(9, _all([(2 * 72300 / root(g * 152.7) / 60, "62"), (deep, "19.9"), (flat, "19.4"), (2 * (deep + flat), "78.5"), (3 / root(g * 0.2), "2.1")]), says="(a) cos(nπx/L), 2L/√(gh). (b) 62 minutes. (c) 19.9 and 19.4 minutes, 78.5 there and back. (d) At an end, not at the node. (e) 2.1 s.")
    old = 3900**2 / (pi * 1.2e-6 * 0.0365**2)
    a(10, _all([(old / 1e15, "3.03"), (old / 3.156e13, "96"), (root(2.4e-6 * old) / 1000, "85"), (3900 / root(pi * 1.2e-6 * 4540e6 * 3.156e7) * 1000, "5.3"), (3900 / 36.5, "107")]), says="(a) $$T_0/\\sqrt{\\pi Dt}$$. (b) 96 million years. (c) 85 km. (d) 5.3 degrees per km. (e) 107 km. The heat then comes from the whole Earth.")
    ball = 9 / (pi**2 * 5) * 60
    core = lambda t: 2 * sum((-1) ** (n + 1) * exp(-n * n * t / ball) for n in range(1, 60))  # noqa: E731
    late = _where(lambda t: core(t) - 2 / 7, 0.5 * ball, 9 * ball)
    inner = lambda x, t: sin(2 * x) / x * exp(-4 * D * t)  # noqa: E731
    rate, bend = _bends(inner, 0.7, 0.2)
    steep = (inner(0.701, 0.2) - inner(0.699, 0.2)) / 0.002
    a(11, _all([(ball, "10.9"), (late, "21.3")]) and close(rate, D * (bend + 2 / 0.7 * steep), rel=1e-4), says="(b) w = 0, sin(nπr/R)/r, R²/(π²D). (c) A quarter. (d) After 21.3 minutes. (e) From the start w = r.")
    zig = [(-1.0) ** k for k in range(60)]
    for _ in range(20):
        zig = [0.0] + _round_of(zig, 0.6)[1:-1] + [0.0]
    wave = [sin(0.7 * j) for j in range(9)]
    lucky = [abs(1 - 4 * q * sin(0.05) ** 2 - exp(-q * 0.01)) for q in (1 / 6, 0.12, 0.25)]
    a(12, rounds_to(abs(zig[30]), "837") and close(_round_of(wave, 0.3)[4], (1 - 1.2 * sin(0.35) ** 2) * wave[4]) and lucky[0] < 0.01 * min(lucky[1:]), says="(a) It is a weighted mean. (b) By 1 − 4r, and it grows 837 times. (d) r = ⅙. (e) ¼.")
    a(13, _all([(280 / pi / 20, "4.456"), (exp(-1.494), "0.224"), (4.455**9 / 1000, "691"), (1e6 / 4.455**9, "1.4"), (1e17 * exp(-25 * 1.494), "6"), (0.1 * 4.455**9 / 1e4, "7")]), says="(a) By parts. (b) The difference has E = 0. (c) E is kept, it is the energy. (d) 1.4 · 10⁻⁶ and 6 · 10⁻¹⁷. (e) About 70,000 degrees.")
    flow = lambda s, K=10: s / (1 + (s / K) ** 2)  # noqa: E731

    def cleaned(line, phi, lam=0.25):
        got = [0] + [phi(q - p) for p, q in zip(line, line[1:])] + [0]
        return [v + lam * (got[i + 1] - got[i]) for i, v in enumerate(line)]

    first = cleaned([10, 14, 10, 50, 46, 50], flow)
    plain = cleaned([10, 14, 10, 50, 46, 50], lambda s: s)
    soft = cleaned([0, 5, 45, 50], flow)
    a("paper", _all([(flow(4), "3.448"), (flow(40), "2.353"), (first[1], "12.28"), (first[2], "11.45"), (first[3], "48.55"), (first[4], "47.72"), (first[3] - first[2], "37.1"), (soft[1], "4.59"), (soft[2], "45.41"), (soft[2] - soft[1], "40.8")]) and plain[1:5] == [12, 21, 39, 48], says="| careful | 12.28 | 11.45 | 48.55 | 47.72 |")
    s = root(0.5)
    a("tops", s * exp(-s * s) > max((s + 0.01) * exp(-((s + 0.01) ** 2)), (s - 0.01) * exp(-((s - 0.01) ** 2))) and rounds_to(s, "0.71"), says="the peak is at 0.71 K")
    land = [[10, 1, 1, 7, 7], [10, 9, 8, 7, 7], [10, 1, 1, 7, 7]]
    held = lambda i, j: land[min(max(i, 0), 2)][min(max(j, 0), 4)]  # noqa: E731
    new = [[(held(i - 1, j) + held(i + 1, j) + held(i, j - 1) + held(i, j + 1)) / 4 for j in range(5)] for i in range(3)]
    a("second hill", new[1][2] == 4.5 and new[1][3] == 7.25 and all(new[1][3] > v for v in (new[1][2], new[1][4], new[0][3], new[2][3])), says="= 7.25. *Now it is higher")


# ----- 15.11 from words to an equation -----------------------------------------


@page(S + "from-words-to-an-equation/")
def _(a):
    hole = math.pi * 0.001**2 * 200 * 3600
    a("step 3, the plug", rounds_to(hole, "2.26") and rounds_to(hole / 3.6, "0.63") and rounds_to(1000 / hole, "442"), says="or 2.26 cubic metres an hour")
    a("step 4, the clocks", rounds_to(442 * math.log(760 / 526), "163") and rounds_to(6 / 2.26, "2.65") and rounds_to(760 * math.exp(-1 / 6 / 2.655), "714"), says="fallen from 760 to 714")
    a("step 5, the measured number", rounds_to(760 / 442, "1.7") and close(760 / 4, 190) and rounds_to(190 * math.log(760 / 526), "70"), says="after 70 hours and not after 163")
    a("step 7, the tank", rounds_to(1200 / 442, "2.7") and close(2 * 442, 884) and rounds_to(884 * 760 / 1200, "560"), says="settles at 884 kilograms")
    rink = _follow(lambda t, x: 240 - x / 1.5, 0, 0.0, 1.5 * math.log(6))
    a("step 8, the skates", close(rink, 300, rel=1e-9) and rounds_to(1.5 * math.log(6), "2.7") and close(300 / 240, 1.25), says="last for 1.5 · ln 6 = 2.7 hours")
    a("step 9, the post", rounds_to(math.exp(0.6 * math.pi), "6.586") and rounds_to(math.exp(1.8 * math.pi), "286") and rounds_to(40000 / math.exp(1.8 * math.pi), "140"), says="So a hand with 140 newtons holds the 40,000")
    m, h = lambda t: 1200 * math.exp(-t / 442), 0.5  # noqa: E731
    a("why it is exact", all(m(t + h) / 442 * h <= m(t) - m(t + h) <= m(t) / 442 * h for t in (0, 100, 900)), says="squeezed between them")
    p, q, s = 2.0, 1.0, 0.1
    salt = _follow(lambda t, u: [p * s - q * u[0] / u[1], p - q], 0, [100.0, 20.0], 15)
    direct = _follow(lambda t, c: p / (20 + (p - q) * t) * (s - c), 0, 5.0, 15)
    a("the outflow drops out", close(salt[0] / salt[1], direct, rel=1e-9) and close(direct, 0.1 + 1960 / 35**2, rel=1e-9), says="The outflow q has dropped out.")
    lost = 1 - 0.5 ** (1 / 3)
    left = _follow(lambda t, x: -3 * lost / 30 * 4 ** (1 / 3) * x ** (2 / 3), 0, 4.0, 60)
    a("example 1", rounds_to(lost, "0.2063") and rounds_to(30 / lost, "145") and close(left, 4 * (1 - 2 * lost) ** 3, rel=1e-6) and rounds_to(left, "0.81") and rounds_to(4 * (1 - 3 * lost) ** 3, "0.22"), says="after 30/0.2063 = 145 days")
    pile = lambda x, t, w=20: _follow(lambda s, y: 0.05 * y - w, 0, x, t)  # noqa: E731
    year = pile(420, 52)
    a("example 2, the two piles", rounds_to(year, "669") and rounds_to(20 * math.log(20), "60") and close(pile(380, 20 * math.log(20)), 0, abs_=1e-6), says="669 after a year")
    a("example 2, the help", rounds_to(20 * math.log(400 / 380), "1.03") and rounds_to(20 * math.log(400 / 131), "22.3") and rounds_to(pile(420, 5, 40), "312") and rounds_to(20 * math.log(400 / (400 - 312)), "30"), says="in a year 22 weeks")
    a("example 3", close(180 / 40, 4.5) and close(0.5 * 40 * 4.5**2, 405) and close(3 * 20 / 30, 2) and rounds_to(3 * math.exp(-0.5), "1.82"), says="After 20 minutes it is 1.82")

    a(1, close(0.03 * 80000, 2400) and close(50 / 0.1, 500) and close(20 / 20, 1), says="(a) x′ = 50 − x/10. (b) y′ = 0.03y − 2,400 in years. (c) A′ = k√A. (d) d′ = k/(r₀ + r d). (e) x′ = 1 up to 80, then (100 − x)/20.")
    a(2, close(180 * 5, 900) and rounds_to(5 * math.log(5), "8.05") and rounds_to(500 - 100 * math.exp(2), "-239") and rounds_to(2 * math.exp(3.6), "73") and rounds_to(2 * math.exp(6), "807"), says="(a) units, 180 − V/5. (b) sign, 0.1(20 − T). (c) extremes, −m/442. (d) rest, a watershed at 500, and the fence: no deer after 8 years. (e) extremes, it needs a ceiling.")
    a(3, rounds_to(math.log(200) / 0.3 / (2 * math.pi), "2.81") and rounds_to(math.exp(0.2 * 6 * math.pi), "43.4") and rounds_to(40000 / 43.4, "922") and 11e6 < 40000 * 286 < 12e6, says="(a) 3 turns. (b) 922 newtons. (c) 40,000 · 286, about 11 million newtons. (d) So that friction helps instead of hindering.")
    grow = lambda x: 0.3 * x * (1 - x / 500) - 30  # noqa: E731
    a(4, rounds_to(_where(grow, 100, 200), "138") and rounds_to(_where(grow, 300, 450), "362") and grow(120) < 0 < grow(200) and grow(400) < 0 and close(_follow(lambda t, x: -5 * math.sqrt(x), 0, 100.0, 2), 25, rel=1e-9), says="(a) to (c) as above. (d) After 4. (e) 138 (watershed) and 362 (steady); 120 dies out.")
    sweet = _follow(lambda t, u: [-3 * u[0] / u[1], 2], 0, [12000.0, 100.0], 50)
    a(5, close(sweet[1], 200) and rounds_to(sweet[0] / 200, "21.2") and rounds_to(120 / 2**1.5, "42.4") and close(12000 - 21.2 * 200, 7760), says="(a) c′ = −5c/(100 + 2t). (b) $$120\\,(100/V)^{5/2}$$, 21.2 grams a litre. (c) 7,760 grams. (d) For the sugar; it gives 42.4, twice too much.")
    leak = lambda x, fall, life: 23 * (x / life - fall)  # noqa: E731
    a(6, _all([(leak(247, 2.1, 57), "51"), (leak(230, 1.0, 57), "70"), (leak(247, 2.1, 52), "61"), (leak(230, 1.0, 52), "79"), (230 / 57, "4.0")]), says="(a) x′ = E − x/57. (b) By 4.0 ppt a year. (c) About 51 and 70 thousand tonnes a year. (d) The leak of old foams should shrink, and this one grew. (e) No, the increase stays nearly the same.")
    slow = lambda t, x: -0.15 * x / (0.05 + x)  # noqa: E731
    late = (0.05 * math.log(60) + 1.18) / 0.15
    a(7, close(_follow(slow, 0, 1.2, late), 0.02, rel=1e-6) and rounds_to(late - 1.18 / 0.15, "1.4") and rounds_to(1.2 * 0.875**7, "0.47") and rounds_to(1.2 * 0.875**9, "0.36") and close(1.2 - 7 * 0.15, 0.15), says="(a) x′ = −0.15; 0.15 at 7. (b) 0.47 and 0.36. (c) x′ = −0.15x/(0.05 + x). (d) 1.4 hours later. (e) Yes under the first, no under the friend's.")
    comes = lambda t: 300 * t * (4 - t)  # noqa: E731
    a(8, close(_area(lambda t: comes(t) - 900, 1, 3), 400, rel=1e-6) and close(_area(lambda t: comes(t) - 900, 1, 4), 0, abs_=1e-4) and close(comes(2), 1200) and rounds_to(400 / 15, "27"), says='(a) At 10; at 9. (b) x′ = a(t) − 900 while x > 0 or a > 900. (c) At 11, 400 people. (d) At 12. (e) 27 minutes; "after the rush" is the worst time.')
    steel, load = 7850 * 9.81, 98100
    plain = load / (3e8 - steel * 3000)
    a(9, rounds_to(3e8 / steel, "3896") and rounds_to(plain * 1e4, "14.2") and rounds_to(7850 * 3000 * plain / 1000, "33.5") and rounds_to(load / 3e8 * 1e4, "3.27") and rounds_to(load / 3e8 * 1e4 * math.exp(3000 / 3896), "7.06") and rounds_to(10 * (math.exp(3000 / 3896) - 1), "11.6"), says="(a) 3,896 metres. (b) 14.2 square centimetres, 33.5 tonnes. (c) A′ = A/3,896. (d) 3.27 and 7.06 square centimetres, 11.6 tonnes. (e) A longer rope only gets thicker, but exponentially.")
    extra = lambda days: _follow(lambda t, w: (50 - 24 * w) / 7700, 0, 0.0, days)  # noqa: E731
    a(10, _all([(50 * 3650 / 7700, "23.7"), (50 / 24, "2.1"), (7700 / 24, "321"), (extra(365), "1.4"), (extra(3650), "2.1"), (100 * (1 - math.exp(-61 / 321)), "17")]) and close(1 - 0.5**3, 0.875), says="(a) 23.7 kilograms. (b) 7,700 w′ = 50 − 24 w. (c) At 2.1 kilograms, clock 321 days, 1.4 and 2.1. (d) Not exactly, a follower would be at 87.5 per cent. (e) It goes back with the same clock.")
    drop = _follow(lambda t, u: [u[1], 9.81 - 3 * u[1] ** 2 / u[0]], 0, [1e-6, 0.0], 3, 40000)
    a(11, close(drop[1], 9.81 / 7 * 3, rel=1e-3), says="(a) r′ = kv. (b) (Mv)′ = Mg. (c) M grows like t⁶. (d) a = g/7; the rest goes into the mist that has to be set in motion.")

    def duck(w, end):
        def rule(t, u):
            r = math.hypot(*u)
            return [-u[0] / r, w - u[1] / r]

        return _follow(rule, 0, [60.0, 0.0], end, 20000)

    near = duck(0.5, 79.5)
    a(12, close(math.hypot(*near) + 0.5 * near[1], 0.375, rel=1e-4) and close(60 / 0.75, 80) and close(duck(1, 400)[1], 30, abs_=0.1) and rounds_to(60 / math.sqrt(0.75), "69.3"), says="(a) as above. (b) It falls by v² − w² a second. (c) After 80 seconds. (d) It stops 30 metres downstream. (e) Straight across, aiming upstream, 69.3 seconds.")
    stay = _area(lambda s: (1 + 4 * s / 3) * math.exp(-4 * s / 3), 0, 1)
    rooms = _follow(lambda t, u: [240 - 4 / 3 * u[0], 4 / 3 * (u[0] - u[1])], 0, [0.0, 0.0], 1)
    a(13, rounds_to(stay, "0.841") and close(240 * stay, sum(rooms), rel=1e-6) and rounds_to(sum(rooms), "202") and rounds_to(360 * (1 - math.exp(-2 / 3)), "175") and close(_area(lambda s: (1 + 4 * s / 3) * math.exp(-4 * s / 3), 0, 60, 200000), 1.5, rel=1e-6), says="(a) Count the groups by the time when they came. (b) ∫S is the mean stay. (c) Only for S = $$e^{-ks}$$. (d) S = (1 + 2s/L) $$e^{-2s/L}$$. (e) 202, between 175 and 240; many rooms lead to the fixed ticket.")

    def net(new, quit_, go, up=0.00125, down=0.002):
        def rule(t, u):
            done = min(down * u[0], up * (u[0] + u[1]))
            return [new - quit_ * u[0] - done, done - go * u[1]]

        return _follow(rule, 0, [0.0, 1.0], 12000, 6000)

    base, many, long, firm = net(4, 0.001, 0.005), net(40, 0.001, 0.005), net(4, 0.001, 0.001), net(4, 0, 0.005)
    a("paper (a) and (c)", close(base[0], 1500, rel=1e-3) and close(base[1], 500, rel=1e-3) and close(many[0], 15000, rel=1e-3) and close(many[1], 5000, rel=1e-3), says="So there are 15,000 downloaders and 5,000 seeds")
    a("paper (d) and (e)", rounds_to(long[0], "1333") and rounds_to(long[1], "2667") and rounds_to(long[0] / 4, "333") and close(firm[0] / 4, 600, rel=1e-3), says="the stay is 600 minutes")
    middle = 1 / 0.0013 - 1 / 0.0044
    a("paper, the real file", rounds_to(0.03 / (0.001 + 1 / middle), "10.5") and rounds_to(0.03 / (0.001 + 1 / middle) / middle / 0.0044, "4.4") and rounds_to(1 / (0.01 + 1 / 600), "86") and rounds_to(1 / 0.003, "333"), says="10.5 downloaders and 4.4 seeds")


# ----- Stage 15 mixed practice -----


def _left_over(c, stream, out, hours):
    """A follower c' = stream - out * c after some hours."""
    return stream / out + (c - stream / out) * math.exp(-out * hours)


@page(S + "mixed-practice/")
def _(a):
    root, ln, exp, pi = math.sqrt, math.log, math.exp, math.pi

    # 1 eight equations: the solutions named, tested against their equations
    a(1, _solves(lambda t, y: t - y / t, lambda t: t * t / 3 + 2 / t, (0.5, 1, 3)) and _roots(4, 5) == (complex(-2, 1), complex(-2, -1)) and close(_follow(lambda t, u: [u[1], math.sin(2 * t) - 4 * u[0]], 0, [0, -0.25], 5)[0], -5 / 4 * math.cos(10), abs_=1e-6) and close(_follow(lambda t, y: y - y**3, 0, 0.2, 20), 1, abs_=1e-6) and close(2**2 / 2 - math.cos(0), -math.cos(pi)), says="(a) Separate. (b) Factor t. (c) Roots −2 ± i. (d) Guess with t. (e) Arrows; it goes to 1. (f) u = y + t. (g) Kept quantity; 2. (h) Pure shapes.")
    # 2 the milk, also walked with the slanted rate
    need = math.log2(1000)
    rate = lambda t: 0.125 + 1.375 * (t / 2 if t < 2 else 1 if t < 3 else (5 - t) / 2 if t < 5 else 0)  # noqa: E731
    a(2, _all([(need, "9.97"), (need * 8, "80"), ((need - 4.5) * 8, "43.7"), (3 + (need - 4.5) * 8, "47"), (2**4.5, "22.6"), (2 ** (43.7 / 8), "44.1")]) and close(_area(rate, 0, 5), 4.5 + 2 * 0.125, abs_=1e-3), says="(a) 80 hours; 47 hours. (b) No difference. (c) 12 hours. (d) Nothing.")
    # 3 the six pictures
    a(3, close(_follow(lambda t, u: [u[1], math.cos(2 * t) - 4 * u[0]], 0, [0, 0], 7)[0], 7 * math.sin(14) / 4, abs_=1e-6) and close(_follow(lambda t, u: [u[1], math.cos(2.4 * t) - 4 * u[0]], 0, [0, 0], 7)[0], (math.cos(14) - math.cos(16.8)) / 1.76, abs_=1e-6) and close(_follow(lambda t, y: 1 + y * y, 0, 0, 1.5), math.tan(1.5), rel=1e-5), says="1 (b), 2 (e), 3 (g), 4 (d), 5 (a), 6 (c); left over (f), which grows by a fixed ratio, and (h), which runs away in a finite time.")
    # 4 the chain
    w = root(9.81)
    slip = root(1.25 * 9.81)
    a(4, _all([(w, "3.132"), (math.acosh(10), "2.993"), (math.acosh(10) / w, "0.96"), (0.1 * w * root(99), "3.12"), (ln(2000), "7.601"), (math.acosh(1000) / w, "2.43"), (ln(10) / w, "0.74"), (slip, "3.502"), (math.acosh(8) / slip, "0.79"), (root(2 * 9.81 * 0.495), "3.12")]) and close(0.2 - (1 - 0.2) / 4, 0, abs_=1e-12), says="(a) x = 0.1 cosh(3.132 t). (b) 0.96 s; 3.12 m/s. (c) 2.43 s; never. (d) More than 20 cm; 0.79 s.")
    # 5 the radon, the round found by walking 20 days
    fade = ln(2) / (3.82 * 24)
    shut, wide = fade + 0.05, fade + 5
    c = 300.0
    for _ in range(20):
        low = _left_over(c, 20, wide, 1)
        c = _left_over(low, 20, shut, 23)
    mean = 20 / shut + (low - 20 / shut) * (1 - exp(-23 * shut)) / (23 * shut)
    a(5, _all([(fade, "0.00756"), (20 / shut, "347"), (1 / shut, "17"), (0.05 / shut, "0.87"), (20 / fade / 10, "265"), (1 / fade / 24, "5.5"), (c, "257"), (low, "6"), (mean, "158"), (20 / (fade + 0.25), "78"), ((23 * 0.05 + 5) / 24, "0.26")]) and close(shut * mean * 23 + (c - low) + 20, 480, abs_=1e-6), says="(a) 347; clock 17 hours; the cracks. (b) About 2,650. (c) Between 6 and 257, mean about 154. (d) 78, half of it.")
    # 6 the washboard road
    worst = 0.6 * 12
    r = lambda v: v / 3.6 / worst  # noqa: E731
    bump = lambda x, q: root((1 + (x / q) ** 2) / ((1 - x * x) ** 2 + (x / q) ** 2))  # noqa: E731
    a(6, _all([(worst * 3.6, "26"), (r(5), "0.193"), (r(80), "3.09"), (1 / (1 - r(5) ** 2), "1.04"), (1 / (r(80) ** 2 - 1), "0.12"), (root(2) * worst * 3.6, "37"), (bump(1, 3), "3.2"), (bump(1, 1), "1.4"), (bump(r(80), 3), "0.17"), (bump(r(80), 1), "0.36")]) and close(bump(root(2), 3), 1) and close(bump(root(2), 1), 1), says="(a) 26 km/h. (b) 1.04; 0.12. (c) From 37 km/h; no, the tyre loses its grip. (d) 3.2 against 1.4; 0.17 against 0.36.")
    # 7 the squirrels: rests, kinds, the end and the watershed at 200 red ones
    wood = lambda x, y: (x * (5 - x - 2 * y), y * (4 - y - x))  # noqa: E731
    mixed = lambda x, y: (x * (5 - x - y), y * (4 - y - 0.5 * x))  # noqa: E731
    T, D, *_ = _roots_of([[-3, -6], [-1, -1]])
    end = lambda law, p, q: _goes(law, (p, q), 40)  # noqa: E731
    edge = _border(lambda g: end(wood, 2, g)[0] > 2.5, 0, 3)
    a(7, wood(3, 1) == (0, 0) and mixed(2, 3) == (0, 0) and wood(2, 1) == (2, 1) and (T, D) == (-4, -3) and close(edge, 0.72, abs_=0.005) and end(wood, 2, 1)[1] > 3.99 and end(wood, 3, 0.8)[0] > 4.99 and close(end(mixed, 2, 1)[0], 2, abs_=1e-3) and _all([(_goes(wood, (2, 1), 1)[0], "2.24"), (_goes(wood, (2, 1), 0.6)[0], "2.4")]), says="(a) 500; 400; twice as much. (b) (5, 0) and (0, 4) stable, (3, 1) saddle, (0, 0) unstable. (c) Both; the greys win. (d) Both stay, at 200 and 300. (e) If each hurts itself more than the other.")
    # 8 the water clock
    level = lambda t: (5 - 0.1 * t) ** 2  # noqa: E731
    a(8, [round(level(t), 9) for t in (0, 10, 20, 30, 40, 50, 60)] == [25, 16, 9, 4, 1, 0, 1] and _all([(10 * (5 - root(12.5)), "14.6"), (50 - 10 * (5 - root(12.5)), "35"), (20 * (4 / 25) ** 0.25, "12.6")]) and _solves(lambda t, y: -0.2 * root(y), level, (1, 20, 45)), says="(a) 9, 4 and 1 cm; 50 minutes. (b) After 14.6 minutes; 35 minutes later. (c) Radius in proportion to the fourth root of the height. (d) It is valid only up to 50 minutes. (e) No.")
    # 9 the launch
    boat = lambda t, v: 0.001 * t - 0.008 * v * v  # noqa: E731
    a(9, close(0.0005 * 30**2, 0.45) and _all([(root(300 / 8), "6.1"), (root((0.3 - 0.0102) / 0.008), "6.02"), (_follow(boat, 0, 0.0, 300), "6.01"), (_follow(boat, 0, 0.0, 100), "2.98"), (_walked_by("middle", boat, 0, 0.0, 100, 4), "2.97"), (_walked_by("middle", boat, 0, 0.0, 75, 3), "2.185"), (_walked_by("middle", boat, 0, 0.0, 50, 2), "1.174"), ((2e3 / root(8)) ** (2 / 3), "79")]), says="(a) Not separable, not linear, and t appears. (b) 0.45 m/s after 30 s; about 6.1 m/s after 300 s. (c) By about 0.1 m/s. (d) 2.97 m/s, half a per cent too small.")
    # 10 the onions, against a walk
    warm = lambda t: (1 - exp(-t)) ** 2 if t > 0 else 0.0  # noqa: E731
    hall = lambda t: warm(t) - warm(t - 1)  # noqa: E731
    top = ln(math.e + 1)
    one = _follow(lambda t, u: [2 * (1 - u[0]), u[0] - u[1]], 0, [0, 0], 1)
    late = _follow(lambda t, u: [-2 * u[0], u[0] - u[1]], 1, one, 3)
    a(10, _all([(one[0], "0.86"), (one[1], "0.40"), (top, "1.31"), (60 * (top - 1), "19"), (hall(top), "0.46"), (-ln(0.0150), "4.2"), (hall(4.2), "0.05"), (late[0], "0.016"), (late[1], "0.16"), (0.4 * exp(-2), "0.05")]) and close(hall(3), late[1], abs_=1e-6) and hall(top) > max(hall(top - 0.01), hall(top + 0.01)), says="(a) 0.86 and 0.40. (b) After 1.31 hours; 0.46. (c) After 4.2 hours. (d) Now the hall, two hours ago the kitchen.")
    # 11 the ham
    clock = lambda size: size**2 / (pi**2 * 0.5)  # noqa: E731
    inside = lambda s: 1 - 4 / pi * sum((-1) ** j / (2 * j + 1) * exp(-((2 * j + 1) ** 2) * s) for j in range(12))  # noqa: E731
    whole = lambda s: 1 - 8 / pi**2 * sum(exp(-((2 * j + 1) ** 2) * s) / (2 * j + 1) ** 2 for j in range(400))  # noqa: E731
    early = 20 / clock(20)
    a(11, _all([(clock(5), "5.07"), (ln(8 / pi), "0.935"), (clock(5) * ln(8 / pi), "4.7"), (clock(20) * ln(8 / pi), "76"), (early, "0.247"), (inside(early), "0.05"), (1 - 4 / pi * exp(-early), "0.005"), (whole(early), "0.36"), (clock(1) * ln(8 / pi), "0.19"), (clock(10) * ln(8 / pi), "19"), (clock(20) / 4, "20")]), says="(a) 4.7 days. (b) 76 days; about 0.05. (c) About 0.19 L² days. (d) It rises to 0.36.")
    # 12 the two parlours
    a(12, _all([(4.4 / 0.6, "7.3"), (0.5 * 4.4 / 0.6 + 3, "6.7"), (1 / (1 - root(0.4)), "2.7"), (root(1.5) - 1, "0.22"), (ln(2) / (root(1.5) - 1), "3.1"), (9 / 14, "0.64")]) and -(-10) - 13 + 3 == 0 and 13 - 1.5 * 10 + 2 == 0, says="(a) 3 and 2; 6.7 and 7.3. (b) Clock 2.7 months. (c) It runs away and in the long run doubles every 3.1 months. (d) Product of the reactions below 1; nothing.")

    # 13 the boat
    glide = _follow(lambda t, u: [u[1], -u[1] ** 2 / 12], 0, [0, 4], 21)
    a(13, _all([(12 * ln(2), "8.3"), (12 * ln(8), "25"), (glide[0], "25"), (glide[1], "0.5"), (12 * ln(1 + 1200), "85"), (4000 / 1201, "3"), (12 * ln(8) + 12, "37")]), says="(a) 8.3 m. (b) 25 m; 21 s. (c) Without a limit. (d) 37 m; the second one.")
    # 14 the ferry cable
    a(14, 480 / 4 == 120 and close(0.6 * 120**2, 8640) and _all([(9.81 / 14400 * 57600 / 8, "4.9"), (9.81 * 16 / 32, "4.9"), (9.81 * 16 / 32 * ((12.1 / 12) ** 2 - 1), "0.08"), (706 * 60 / 8640, "4.9"), (0.6 * 9.81 * 120, "706")]) and 0.002 < 1467.9 * (math.cosh(120 / 1467.9) - 1) - 4.905 < 0.005, says="(a) 120 m/s. (b) 8,640 N. (c) 4.9 m. (d) gt²/32. (e) About 1.7 per cent, 8 cm.")
    # 15 the toast, with the smoke spread over ten minutes
    slow = _follow(lambda t, u: [(1200 if t < 1 / 6 else 0) / 80 - 1.5 * u[0], u[0]], 0, [0, 0], 12, 24000)
    a(15, close(slow[1], 200 / 120, abs_=0.002) and _all([(200 / 120, "1.67"), (0.6 * 200 / 120, "1.0"), (1 - exp(-1.5), "0.78"), (exp(-1.5), "0.22"), (1 - exp(-0.75), "0.53")]), says="(a) 1.67 mg/m³ times hours. (b) Nothing. (c) 1.0 instead of 1.67. (d) 22 per cent. (e) The peak.")
    # 16 the two swings
    pair = lambda own: lambda t, u: [u[1], -4 * u[0] - 0.4 * (u[0] - u[2]), u[3], -own * u[2] - 0.4 * (u[2] - u[0])]  # noqa: E731
    at = pi / (root(4.8) - 2)
    given = _follow(pair(4), 0, [1, 0, 0, 0], at, 6000)
    seen, u = 0.0, [1, 0, 0, 0]
    for i in range(1200):
        u = _follow(pair(6.25), 0, u, 0.05, 4)
        seen = max(seen, abs(u[2]))
    low1, low2 = 5.525 - root(1.125**2 + 0.16), 5.525 + root(1.125**2 + 0.16)
    a(16, _all([(at, "16.5"), (root(4.8), "2.191"), ((root(4.8) - 2) / 2, "0.0954"), (low1, "4.33"), (low2, "6.72"), ((4.4 - low1) / 0.4, "0.17"), (seen, "0.33")]) and close(0.8 / root(0.64 + 2.25**2), 0.335, abs_=1e-3) and abs(given[0]) < 0.01 and close(abs(given[2]) ** 2 + given[3] ** 2 / 4.39, 1, abs_=0.02), says="(a) p″ = −4p, q″ = −4.8q. (b) They hand the motion over; 16.5 s. (c) Together or against each other. (d) Eigenvectors; at most 0.34.")
    # 17 the mud
    grains = lambda t: 8000 / (10 + t)  # noqa: E731
    a(17, _all([(grains(20), "267"), (grains(60), "114"), (8000 / 65, "123"), (800 / 64, "12")]) and grains(30) == 200 and grains(70) == 100 and _solves(lambda t, y: -y * y / 8000, grains, (0, 10, 60)), says="(a) They contradict it. (b) N = 8,000/(10 + t); 114. (c) 20 and 40 minutes. (d) 5 minutes; 123.")
    # 18 the shelf
    loose = lambda x, n: (x**4 - 2 * n * x**3 + n**3 * x) / 24  # noqa: E731
    fixed = lambda x, n: x**2 * (n - x) ** 2 / 24  # noqa: E731
    a(18, close(loose(0.5, 1), 5 / 384) and close(fixed(0.5, 1), 1 / 384) and _all([(1.5**4, "5.06"), (3 * 1.5**4, "15"), (3 * 1.5**4 / 5, "3.0"), (1.5 ** (4 / 3), "1.72"), (19 * 1.5 ** (4 / 3), "33")]) and close(loose(1, 1), 0, abs_=1e-12), says="(a) As shown. (b) 15 mm. (c) 3 mm. (d) 1.72 times.")
    # 19 the armies
    left = _follow(lambda t, u: [-0.1 * u[1], -0.1 * u[0]], 0, [10, 8], 10 * ln(3))
    a(19, close(left[0], 6, abs_=1e-6) and close(left[1], 0, abs_=1e-6) and _all([(10 * ln(3), "11"), (root(68), "8.2"), (root(14), "3.7"), (8 * root(2), "11.3")]), says="(a) The ten; 6. (b) 11 s. (c) 8.2. (d) The eight, 3.7 left; 11.3 archers. (e) x − y is kept.")
    # 20 the hail, against a walk in time
    big = 2 * 9.81 * 50
    fall = _follow(lambda t, u: [u[1], 9.81 - 9.81 * u[1] ** 2 / big], 0, [0, 0], 1.45)
    a(20, _all([(root(2 * 9.81 * 10), "14"), (root(big), "31"), (root(big * (1 - exp(-0.2))), "13"), (3.6 * root(big), "113"), (900 * pi / 6 * 0.05**3, "0.059"), (0.5 * 0.0589 * big, "29"), (1 - exp(-3), "0.95"), (root(0.95), "0.97")]) and 5**4 == 625 and close(fall[1] ** 2, big * (1 - exp(-fall[0] / 50)), rel=1e-6), says="(a) 14 and 31 m/s. (b) About three times 1,000 diameters: 30 m and 150 m. (c) 13 m/s; 14 m/s. (d) 625 times.")
    # 21 the salt
    water = 1.4e21 / 3.7e16
    a(21, _all([(water / 1000, "37.8"), (water * 1800 / 1e6, "68"), (water * 400 / 1.3 / 1e6, "12"), (water * 410 / 14 / 1e6, "1.1"), (4500 / 68, "66")]), says="(a) 68 million years; y′ = a. (b) 12 and 1.1 million; they contradict each other. (c) The mean stay. (d) It is at rest; old salt water should be equally salty.")
    # 22 the tunnel
    pace = root(9.81 / 6.371e6)
    a(22, _all([(pace, "0.001241"), (pi / pace / 60, "42"), (pace * 6.371e6 / 100, "79"), (6371 - root(6371**2 - 250**2), "4.9"), (pace * 250000 / 10, "31"), (2 * root(2 * 6.371e6 / 9.81) / 60, "38"), (2 * pi / pace / 60, "84")]), says="(a) 42 minutes; 7,900 m/s. (b) 42 minutes; 4.9 km; 310 m/s. (c) 38 minutes. (d) The pull grows with the way.")
    # 23 the exercise book
    wild, calm = [0.0], [0.0]
    for _ in range(4):
        wild.append(wild[-1] - 0.1 * 50 * (wild[-1] - 1))
        calm.append((calm[-1] + 5) / 6)
    a(23, [round(v) for v in wild] == [0, 5, -15, 65, -255] and close(1 - calm[1], 1 / 6) and _solves(lambda t, y, v: exp(-t) - 2 * v - y, lambda t: t * t * exp(-t) / 2, (0.5, 1, 3), 2) and close(1 - exp(-5), 1, abs_=0.01), says="(a) The solution ends at t = 1. (b) $$\\tfrac12t^2e^{-t}$$. (c) Not linear. (d) h must be below 0.04.")
    # 24 the ruler
    steel = lambda x, v: (v, -0.2 * v + x - x**3)  # noqa: E731
    side = lambda v: _goes(steel, (-1, v), 60, 6000)[0]  # noqa: E731
    loss = 0.2 * 2 / 3 * (1 - 0.5**1.5)
    a(24, _all([(root(0.5), "0.71"), (loss, "0.086"), (root(0.5 + 2 * loss), "0.82"), (root(1.99), "1.41"), (exp(-0.1 * 2 * pi / root(1.99)), "0.64"), (-0.1 + root(1.01), "0.90"), (_border(lambda v: side(v) < 0, 0.7, 1.1, 14), "0.834")]) and [round(side(v)) for v in (0.6, 1.0, 1.34, 1.38, 1.6, 1.97, 2.01, 2.68, 2.75)] == [-1, 1, 1, -1, -1, -1, 1, 1, -1], says="(a) −1 and 1 spirals inwards, 0 a saddle. (b) v²/2 − x²/2 + x⁴/4. (c) 0.71. (d) About 0.82. (e) It comes back over the hill; more force is not surer.")


# ----- Stage 15 paper lab -----


def _spread(gives, people, first, days, gentle=False):
    """The scheme of 1927: new cases and unaffected people, day by day."""
    left, new, seen = people - first, [first], [people - first]
    for t in range(1, days + 1):
        danger = sum(g * new[t - 1 - k] for k, g in enumerate(gives) if t - 1 - k >= 0)
        new.append(left * (1 - math.exp(-danger)) if gentle else left * danger)
        left -= new[-1]
        seen.append(left)
    return new, seen


def _spared(people, first, a):
    """The unaffected at the end: x = (N - y0) e^(-A(N - x)), the lowest root."""
    x = 0.0
    for _ in range(5000):
        x = (people - first) * math.exp(-a * (people - x))
    return x


def _air(p):
    x, y, z = p
    return [10 * (y - x), x * (28 - z) - y, x * y - 8 * z / 3]


def _doubled(p, n, h=0.01):
    """Lorenz's double approximation."""
    path = [p]
    for _ in range(n):
        once = [a + h * v for a, v in zip(p, _air(p))]
        twice = [a + h * v for a, v in zip(once, _air(once))]
        p = [(a + b) / 2 for a, b in zip(p, twice)]
        path.append(p)
    return path


def _hosts(back, both):
    """The share infected when -ln(1-p) = back p' and -ln(1-p') = (both/back) p."""
    gap = lambda p: -math.log(1 - p) - back * (1 - math.exp(-both / back * p))  # noqa: E731
    return _where(gap, 1e-4, 1 - 1e-9)


@page(S + "paper-lab/")
def _(a):
    root, ln, exp, pi = math.sqrt, math.log, math.exp, math.pi

    # 1 the calendar
    leaves, infects = [0, 0.2, 0.5, 1], [0, 0.0005, 0.00125, 0.00125]
    still = [1.0]
    for v in leaves:
        still.append(still[-1] * (1 - v))
    gives = [f * b for f, b in zip(infects, still)]
    new, left = _spread(gives[1:], 1000, 10, 20)
    a(1, close(sum(still), 3.2) and [round(b, 3) for b in still] == [1, 1, 0.8, 0.4, 0] and close(0.2 * 2 + 0.4 * 3 + 0.4 * 4, 3.2) and [round(g, 5) for g in gives] == [0, 0.0005, 0.001, 0.0005] and _all([(new[1], "4.95"), (new[2], "12.29"), (new[3], "15.66"), (left[9], "665"), (left[10], "576"), (left[11], "486"), (new[11], "90.6")]) and new.index(max(new[1:])) == 11, says="(a) 1, 1, 0.8, 0.4, 0. Mean 3.2 days. (b) 0.0005, 0.001, 0.0005. A · N = 2 is the number whom one case infects at the beginning. (c) 4.95, 12.29, 15.66. (d) The wave turns when the number of the unaffected goes through 1/A = 500.")
    # 2 the quick one
    g = _where(lambda q: q**3 - 0.5 * q * q - q - 0.5, 1, 2)
    ends = [_spread(c, 1000, 10, 400, True)[1][-1] for c in (gives[1:], [0.002], [0, 0, 0.002], [0.0002, 0, 0.0018])]
    a(2, _all([(g, "1.44"), (ln(2) / ln(1.44), "1.9"), (700 * 0.002 * 600, "840"), (exp(-0.002 * 800.2), "0.2018"), (990 * 0.2018, "199.8")]) and all(close(e, 199.796, abs_=0.01) for e in ends) and close(ends[0], _spared(1000, 10, 0.002), rel=1e-6), says="(a) 2 and 1.44. Doubling in 1 day and in 1.9 days. (b) 840 of 700. Somebody would be infected twice. (c) Each case takes A off ln x, whenever it gives it off. (d) 990 · 0.2018 = 199.8. It sets the speed, not the end.")
    quick, slow = _spread([0.002], 1000, 10, 40, True)[0], _spread(gives[1:], 1000, 10, 40, True)[0]
    a("two waves", 1.9 < max(quick) / max(slow) < 2.1 and max(quick[15:]) < 1, says="its worst day is twice as bad")
    # 3 the end
    p = 1 - _spared(1000, 0, 0.002) / 1000
    a(3, _all([(p, "0.797"), (1000 - 1000 * p, "203"), (_spared(1000, 1, 0.002), "202.8"), (_spared(1000, 10, 0.002), "199.8"), (_spared(1000, 100, 0.002), "171.7"), (-ln(1 - 0.7968), "1.594")]) and all(-ln(1 - q) > q for q in (0.001, 0.1, 0.5, 0.99)), says="(a) ln x falls by A · N · p. (b) p = 0.797. 203 are spared. (c) Hardly anything: 3 in 1,000 between one and ten. (d) −ln(1 − p) grows without limit, and it is always larger than p.")
    # 4 the hill
    hill = lambda x: x * exp(-0.002 * x)  # noqa: E731
    a(4, _all([(_spared(600, 0, 0.002), "412"), (_spared(1000, 0, 0.002), "203"), (_spared(1500, 0, 0.002), "89"), (600 * 0.6866, "412"), (exp(-0.376), "0.6866"), (1500 * 0.0595, "89"), (hill(600), "180.7"), (hill(412), "180.7")]) and all(close(hill(n), hill(_spared(n, 0, 0.002)), rel=1e-6) for n in (600, 1000, 1500, 2500)) and hill(499) < hill(500) > hill(501), says="(a) 600 · 0.6866 = 412 and 1,500 · 0.0595 = 89. (b) ln x − A x is kept. (c) At 1/A = 500. Start and landing lie equally high on both sides. (d) In the spared one, 450 against 412. Neither for the moment, but the spared town lies closer to the edge.")
    # 5 twice the excess
    over = [_spared(500 * q, 0, 0.002) for q in (1.05, 1.2, 2)]
    a(5, _all([((525 - over[0]) / 500, "0.098"), ((600 - over[1]) / 500, "0.376"), ((1000 - over[2]) / 500, "1.594"), (1 / 0.0022, "454.5"), (2 * 45.5, "91"), (500 - _spared(500, 0, 0.0022), "88"), (412 * exp(-0.0022 * 412), "166.4"), (500 * exp(-1.1), "166.4")]), says="(a) The hill is symmetric at the top, so n on one side becomes n on the other. (b) 0.10, 0.40, 2.00. Good to about 20 per cent of excess. (c) 91. (d) Nothing. Two towns almost alike, and one has an epidemic.")
    # 6 two hosts
    a(6, close(4 * 0.3, 1.2) and close(2 * 0.3, 0.6) and _all([(2 * q / (1 + q), s) for q, s in ((0.1, "0.18"), (1, "1.00"), (10, "1.82"))]) and close(1.1 * _hosts(1, 1.1), 0.098, abs_=5e-4) and close(1.1 * _hosts(100, 1.1), 0.194, abs_=3e-3), says="(a) If A N · A′N′ > 1. (b) 1.2, yes. Then 0.6, no. (c) 0.18n, n, 1.82n. With very many mosquitoes. (d) Exact only in the first approximation: 0.098 instead of 0.100.")
    # 7 the curve of Bombay
    bell = lambda t: 890 / math.cosh(0.2 * t - 3.4) ** 2  # noqa: E731
    dead = lambda t: 4450 * (math.tanh(0.2 * t - 3.4) + math.tanh(3.4))  # noqa: E731
    b, c = 0.4, 0.0000449
    sizes = [(1 + b / q, q * (1 + b / q) ** 2 / (2 * c), 4 / q) for q in (7, 1, 0.25)]
    a(7, close(_area(bell, -80, 120), 8900, rel=1e-6) and close(3.4 / 0.2, 17) and _all([(math.tanh(3.4), "0.9978"), (890 * (1 - 0.9956), "3.9"), (2 * 890 * 0.9978 / 4450, "0.399"), (890 / 4450**2, "0.0000449"), (sizes[0][0], "1.06"), (sizes[1][0], "1.40"), (sizes[2][0], "2.60"), (sizes[0][1] / 1e3, "87"), (sizes[1][1] / 1e3, "21.8"), (sizes[2][1] / 1e3, "18.8"), (sizes[0][2], "0.6"), (ln(2) / 0.4, "1.7")]) and all(close(bell(t), 3.956 + 0.39911 * dead(t) - 890 / 4450**2 * dead(t) ** 2, abs_=0.05) for t in (0, 9, 17, 25)), says="(a) 8,900, week 17. (b) Three terms of the series, times l. (c) 3.9, 0.399 and 0.0000449. (d) Four constants. R = 1.06, 1.40, 2.60 with x₀ = 87,000, 21,800, 18,800.")
    # 8 three looks; the full law walked
    q = 0.16 + 2 * 1.4 * 4 / 21800
    full = _follow(lambda t, u: [-1.4 / 21800 * u[0] * u[1], 1.4 / 21800 * u[0] * u[1] - u[1]], 0, [21800, 4], 60, 6000)
    lone = [r for r in ((224.5 + root(224.5**2 - 4 * 224.5)) / 2, (224.5 - root(224.5**2 - 4 * 224.5)) / 2)]
    a(8, _all([(q, "0.1605"), (root(q), "0.4006"), (21800 / 3.92, "5561"), (5561 * 0.4006, "2228"), (5561 * 0.1605, "893"), (1.4 * 8900 / 21800, "0.57"), (exp(-0.57), "0.566"), (1 - 0.57 + 0.57**2 / 2, "0.592"), (2 * c * 1e6, "89.8"), (89.8 / 0.4, "224.5"), (lone[0], "223.5"), (lone[1], "1.0045"), (0.4 / 0.0045, "89"), (0.4 / 222.5, "0.0018"), (168 / 89, "1.9"), (1.0045**2 / 0.0045, "224.2")]) and close(21800 - full[0], 11100, rel=0.01) and 1 / (0.4 / 222.5) / 52 > 10, says="(a) 2,228 instead of 893. The root in front should be −q itself. (b) 0.57. The series gives 0.592 instead of 0.566, and the total is a fifth too low. (c) R = 1.0045 with two hours, or R = 223.5 with ten years. (d) It promises peace, and the plague came every spring. The season, and not a lack of the unaffected, ended it.")
    # 9 reading the law
    p0, twin = _doubled([1.0, 2.0, 5.0], 300)[-1], _doubled([-1.0, -2.0, 5.0], 300)[-1]
    a(9, _air([0, 1, 0]) == [10, -1, 0] and _air([0, 0, 5])[:2] == [0, 0] and close(p0[0], -twin[0], abs_=1e-9) and close(p0[2], twin[2], abs_=1e-9), says="(a) X follows Y, with the clock 1/10. (b) The turning drives it, the evening out slows it. With Z = 28 there is no difference left to carry. (c) Both signs cancel. Every state has a twin that turns the other way. (d) It comes to rest. X′ = 10, Y′ = −1, Z′ = 0.")
    # 10 the bounded room
    fall = lambda x, y, z: x * _air([x, y, z])[0] + y * _air([x, y, z])[1] + (z - 38) * _air([x, y, z])[2]  # noqa: E731
    a(10, all(close(fall(*s), -10 * s[0] ** 2 - s[1] ** 2 - 8 / 3 * (s[2] - 19) ** 2 + 8 / 3 * 361, abs_=1e-6) for s in ((1, 2, 3), (-4, 7, 30), (20, -5, 50))) and _all([(8 / 3 * 361, "962.7"), (exp(-41 / 3 * 0.7), "0.00007"), (41 / 3 * 0.7, "9.57"), (fall(0, 0, 19), "962.7")]), says="(a) 38 = 28 + 10 makes XY cancel. (b) Far out H always falls. All paths stay in a bounded room. (c) By the factor 0.00007. (d) A cloud can become flat and long. The volume shrinks, and the distances grow.")
    # 11 the origin
    lift = (-11 + root(1201)) / 2
    grow = _doubled([0.0, 1.0, 0.0], 25)
    a(11, _all([(lift, "11.83"), (-11 - lift, "-22.83"), (root(72), "8.49"), (exp(11.83 * 0.05), "1.81"), (36 / 20, "1.80"), (66 / 36, "1.83"), (115 / 66, "1.74")]) and all(abs(int(10 * grow[k][1]) - v) <= 1 for k, v in zip((0, 5, 10, 15, 20, 25), (10, 12, 20, 36, 66, 115))) and max(abs(v) for v in _air([root(72), root(72), 27])) < 1e-9, says="(a) The origin, and (±8.49, ±8.49, 27) if r > 1. (b) 11.83, −22.83 and −8/3. A saddle. (c) 1.81. Yes, as soon as the fading part has gone. (d) Everything dies away. No rolls.")
    # 12 the turning states
    poly = lambda v, r: v**3 + 41 / 3 * v * v + 8 / 3 * (r + 10) * v + 160 / 3 * (r - 1)  # noqa: E731
    edge = 3760 / 152
    swing = complex(0, root(8 / 3 * (edge + 10)))
    real = _where(lambda v: poly(v, 28), -14, -13)
    half = (-41 / 3 - real) / 2
    turn = root(-1440 / real - half * half)
    folds = lambda r: sum(1 for i in range(24000) if poly(-i / 2000, r) * poly(-(i + 1) / 2000, r) < 0)  # noqa: E731
    a(12, close(edge, 470 / 19) and abs(poly(swing, edge)) < 1e-9 and _all([(edge, "24.74"), (real, "-13.855"), (half, "0.094"), (turn, "10.19"), (2 * pi / turn, "0.616"), (exp(0.094 * 0.617), "1.06"), (2.143 ** (1 / 12), "1.066"), (poly(0, 1.2), "10.67"), (poly(-1, 1.2), "-6.53"), (poly(-3, 1.2), "17.07"), (poly(-12, 1.2), "-107.7")]) and folds(1.2) == folds(1.345) == 3 and folds(1.347) == 1, says="(a) 24.74. (b) 0.094 ± 10.19i. 0.617 units, growth by 6 per cent. (c) 62 steps, and 6 to 7 per cent. (d) It is wrong. At r = 1.2 all three roots are real.")
    # 13 the first two steps
    two = _doubled([0.0, 1.0, 0.0], 2)
    a(13, [round(v, 6) for v in two[1]] == [0.0945, 1.00405, 0.000495] and [round(v, 5) for v in two[2]] == [0.18173, 1.03312, 0.00189] and [int(10 * v) for v in two[2]] == [1, 10, 0] and close(1 + 0.005 * (-1 + 1.81), 1.00405), says="(a) (0.0945, 1.00405, 0.000495). (b) The mean of the slopes at both ends, instead of the slope in the middle. (c) 1, 10, 0. A cut-off number is a different start.")
    # 14 the 6,000 steps again
    path = _doubled([0.0, 1.0, 0.0], 3000)
    tops = [(n, int(10 * path[n][2])) for n in range(1, 3000) if path[n - 1][2] < path[n][2] >= path[n + 1][2]]
    old = [483, 287, 288, 289, 290, 292, 293, 295, 296, 298, 300, 302, 304, 307, 309, 312, 315, 319, 323, 328, 333, 339, 347, 357, 371]
    a(14, [m for _, m in tops[:25]] == old and [m for _, m in tops[25:31]] == [396, 402, 389, 421, 359, 374] and int(10 * path[105][2]) == 287 and _all([(ln(10) / 0.9, "2.6"), (100 * ln(10) / 0.9, "256"), (19**0.25, "2.1"), (exp(0.9 * 0.72), "1.9")]), says="(a) A misprint, 287 is right. (b) It doubles about once per round. Neither. (c) 256 steps. (d) Only finitely many numbers fit into it.")
    apart = _doubled([0.0, 1.001, 0.0], 3000)
    a("two starts", max(abs(path[n][0] - apart[n][0]) for n in range(1500, 2201)) < 0.6 and max(abs(path[n][0] - apart[n][0]) for n in range(2500, 2600)) > 5, says="For more than 2,200 steps one covers the other")
    # 15 the map of the tops
    a(15, _all([((395 - 376) / 11, "1.7"), ((413 - 426) / 3, "-4.3"), ((342 - 370) / 22, "-1.3"), ((413 - 385) / (391 - 404), "-2.2"), (395 + 7 / 9 * 26, "415")]) and [m - 398 for m in (397, 399, 394, 405, 384, 443)] == [-1, 1, -4, 7, -14, 45], says="(a) About 415, then about 368. (b) 1.7, −4.3, −1.3. Every error grows. (c) It ends in the origin. (d) It is unstable, with the slope −2.2.")
    # 16 the roof, in fractions
    from fractions import Fraction as Q

    roof = lambda m: 2 * m if m < Q(1, 2) else 2 - 2 * m  # noqa: E731
    rounds = []
    for top in (Q(2, 3), Q(2, 5), Q(2, 7), Q(2, 9)):
        m, k = roof(top), 1
        while m != top:
            m, k = roof(m), k + 1
        rounds.append(k)
    u, v = Q(4, 10), Q(401, 1000)
    for _ in range(6):
        u, v = roof(u), roof(v)
    a(16, rounds == [1, 2, 3, 3] and abs(u - v) == Q(64, 1000) and _all([(math.log2(10), "3.3"), (5 / 3.3, "1.5")]), says="(a) One, two, three and three values in turn. (b) 0.064. (c) 3.3 rounds. (d) In about 1.5 days.")
    # 17 layers
    a(17, _all([(1.5**4, "5.06"), (exp(2), "7.39"), (1.5**8, "25.6"), (1.25**8, "5.96"), (1.125**16, "6.58"), (exp(2) - 1.5**4, "2.33"), (exp(2) - 1.25**8, "1.43"), (exp(2) - 1.125**16, "0.81")]), says="(a) 5.06. (b) h′ = 0.5h from 0 to 4, and 7.39. (c) 25.6, no. (d) f must become smaller by the same factor. 5.96 and 6.58. The size of the step is missing.")
    # 18 turning round
    spin = _follow(lambda t, u: [-pi * u[1], pi * u[0]], 0, [1, 0], 1)
    a(18, close(1 - 2, -1) and close(spin[0], -1, abs_=1e-6) and close(spin[1], 0, abs_=1e-6) and close(exp(-2), 0.14, abs_=5e-3), says="(a) f(h) = −2h. (b) The paths would have to cross. (c) h′ = −2h. It only shrinks. The step is so coarse that it jumps over 0. (d) x′ = −πy, y′ = πx, half a turn.")
    # 19 the price of a push
    end = 2 * exp(0.5)
    loss = lambda start, th: (start * exp(th) - 3) ** 2 / 2  # noqa: E731
    a(19, _all([(end, "3.297"), (end - 3, "0.297"), ((end - 3) * exp(0.5), "0.490"), ((end - 3) * end, "0.981"), (0.5 - 0.0981, "0.4019"), (2 * exp(0.4019), "2.989"), (loss(2, 0.5), "0.0442"), (loss(2, 0.4019), "0.00006"), (2.001 * exp(0.5), "3.29909"), (loss(2.001, 0.5), "0.044728"), (loss(2, 0.5) * 1000, "44.236")]) and close((loss(2, 0.5 + 1e-6) - loss(2, 0.5 - 1e-6)) / 2e-6, 0.981, abs_=5e-4) and close(_area(lambda t: (end - 3) * exp((1 - t) / 2) * 2 * exp(t / 2), 0, 1), 0.981, abs_=5e-4), says="(a) 3.297 and 0.297. (b) 0.297$$e^{0.5(1-t)}$$. (c) 0.981 both ways. (d) Two changes of sign cancel. One collects on the way back. (e) 2.989.")
    # 20 three layers
    f = 1 + 0.5 / 3
    last = 2 * f**3 - 3
    many = lambda n: (2 * (1 + 0.5 / n) ** n - 3) * 2 * (1 + 0.5 / n) ** (n - 1)  # noqa: E731
    a(20, _all([(2 * f, "2.333"), (2 * f * f, "2.722"), (2 * f**3, "3.176"), (last, "0.176"), (last * f, "0.205"), (last * f * f, "0.239"), (last * f**3, "0.279"), (many(3), "0.479"), (many(30), "0.917"), (many(300), "0.974"), (0.1759 * 2.7222 / 3, "0.1596")]), says="(a) 2.333, 2.722, 3.176 and 0.176. (b) 0.205, 0.239, 0.279. (c) 0.479. (d) No, each is right for its own law.")
    # 21 walking back
    a(21, close(1e6 * 4 * 128 * 100 / 1e9, 51.2) and _all([(exp(20) / 1e6, "485"), (1e-5 * 485e6 / 1e3, "4.85"), (exp(5), "148"), (1e-5 * 148, "0.0015"), (exp(41 / 3) / 1e4, "86"), (-41 / 3 - 0.9, "-14.6")]) and 1e-5 / exp(-20) > 4800, says="(a) 51 gigabytes and 0.5. (b) About 4,850 instead of 1. (c) When the law makes differences smaller. (d) 0.0015. (e) No, not for more than about one unit of time.")
    # 22 Euler back
    a(22, _all([(0.99**10, "0.904"), (0.9999**100, "0.990"), (1.000025**10, "1.00025")]) and close((1 + 0.1 + 0.005) * (1 - 0.1 + 0.005), 1 + 0.1**4 / 4), says="(a) (1 + h)(1 − h) = 1 − h². (b) 0.904 and 0.990. (c) 1 + h⁴/4 per step, 1.00025 in all.")
    # 23 the trace
    rows = _table([[1, 2], [0, -0.5]], 1)
    a(23, close(rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0], exp(0.5), rel=1e-6) and _all([(exp(0.5), "1.6487"), (1 / 1.6487, "0.607"), (exp(-0.5), "0.607"), (3072**3 / 3 / 1e9, "9.7")]) and close(1 - 0.1**2, 0.99), says="(a) 1 + h(a + d) + h²(ad − bc). (b) 0.607 both ways. (c) Lorenz's shrinking volume. (d) 9.7 thousand million against a sum of 3,072 numbers.")
    # 24 the table
    a(24, [round(100 * e) for e in (1.60, 0.41, 0.47, 0.42)] == [160, 41, 47, 42] and _all([(root(41), "6.4"), (root(83), "9.1"), (0.38 / 5, "0.076"), (0.22 - 0.076, "0.144")]) and close(6 * 0.076 + 0.144, 0.60), says="(a) 160, 41, 47, 42. Only the first stands out. (b) 0.076 million, and 0.144 million are left. (c) A ResNet with shared blocks.")
    # 25 the footnote
    a(25, close(100 / 80, 1.25) and close(100 / 50, 2), says="(a) 50, and in truth 80. An advantage of 1.25 instead of 2. (b) Errors are inherited with the quotation. (c) Without a reason, a surprise is first of all a question for the program that did the counting.")
