"""Answer checks of Stage 15, Differential equations."""

from __future__ import annotations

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
