"""Stage 3, Functions: the answers of every page, computed again."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to, sig  # noqa: F401

S = "/math/functions/"

LEAFLET = {0: 0, 1: 5.6, 2: 8.0, 3: 8.4, 4: 7.7, 6: 5.5, 8: 3.6, 12: 1.4}


def is_function(pairs) -> bool:
    seen = {}
    for x, y in pairs:
        if x in seen and seen[x] != y:
            return False
        seen[x] = y
    return True


@page(S + "what-a-function-is/")
def what(a):
    a("leaflet", LEAFLET[3] == 8.4 and LEAFLET[6] == 5.5 and 24 not in LEAFLET and len(set(LEAFLET.values())) == 8)
    f = lambda x: x * x - 3 * x  # noqa: E731
    a("step3", f(4) == 4 and f(-2) == 10 and f(1) == -2 and all(f(k + 1) == k * k - k - 2 for k in range(-9, 10)) and any(f(k + 1) != f(k) + f(1) for k in range(-9, 10)))
    a("E1", all(f(2 * x) == 4 * x * x - 6 * x for x in range(-9, 10)) and all(F(f(x + h) - f(x), h) == 2 * x + h - 3 for x in range(-9, 10) for h in (1, 2, -3, F(1, 2))) and f(5) == 10 and f(4) == 4, says="2x + h - 3")
    c = lambda k: F(240, k) + 15  # noqa: E731
    a("E2", [c(k) for k in (1, 2, 3, 4, 5, 6, 8)] == [255, 135, 95, 75, 63, 55, 45] and rounds_to(c(7), "49.29") and rounds_to(240 / 35, "6.86") and 4 * 75 == 240 + 4 * 15, says=["49.29", "\\approx 6.86"])
    a("E3", close(5 * 4 / 2, 10) and close(5 * 0.1, 0.5) and close(5 * 0.01, 0.05), says="**Answer:** no")
    g = lambda t: 3 * t * t - 2 * t + 1  # noqa: E731
    a(1, g(0) == 1 and g(-1) == 6 and g(F(1, 2)) == F(3, 4) and all(g(2 * k) == 12 * k * k - 4 * k + 1 for k in range(-5, 6)) and all(g(k + h) == 3 * k * k + 6 * k * h + 3 * h * h - 2 * k - 2 * h + 1 for k in range(-5, 6) for h in range(-5, 6)) and g(2) == 9, says="12a^2 - 4a + 1")
    a(2, [is_function(t) for t in ([(1, 4), (2, 4), (3, 4)], [(1, 4), (1, 5), (2, 6)], [(-2, 4), (2, 4), (0, 0)], [(5, 1), (6, 2), (5, 1)])] == [True, False, True, True], says="(a), (c) and (d) are functions")

    def defined(fn, x):
        try:
            v = fn(x)
        except (ZeroDivisionError, ValueError):
            return False
        return not isinstance(v, complex)

    grid = [F(k, 4) for k in range(-40, 41)]
    root = lambda v: math.sqrt(v)  # noqa: E731  (raises ValueError below 0)
    a(
        3,
        all(defined(lambda x: 1 / (x - 4), x) == (x != 4) for x in grid)
        and all(defined(lambda x: root(2 * x + 6), x) == (x >= -3) for x in grid)
        and all(defined(lambda x: 1 / root(x), x) == (x > 0) for x in grid)
        and all(defined(lambda x: (x + 1) / (x * x - 9), x) == (x not in (3, -3)) for x in grid)
        and all(defined(lambda x: root(9 - x * x), x) == (-3 <= x <= 3) for x in grid),
        says="Domain $$[-3, 3]$$",
    )
    a(4, min(x * x + 3 for x in grid) == 3 and max(5 - abs(x) for x in grid) == 5 and (2 * 0 - 1, 2 * 4 - 1) == (-1, 7) and {2 * x - 1 for x in (0, 1, 2)} == {-1, 1, 3}, says="$$[3, \\infty)$$, $$(-\\infty, 5]$$, $$[-1, 7]$$ and $$\\{-1, 1, 3\\}$$")
    a.words(5, 13)
    a(6, all(3 * (p + q) == 3 * p + 3 * q for p in grid for q in grid) and (2 * 2 + 1, 2 + 2) == (5, 4) and (3 * 2 + 2, 5 + 5) == (8, 10) and F(1, 2) != 2, says="only (a)")
    C = lambda k: 35 + F(12, 100) * k  # noqa: E731
    a(7, C(100) == 47 and C(5000) == 635 and C(250) == 65 and rounds_to(365 / 0.12, "3041.7") and C(3000) == 395 and C(3100) == 407 and len(range(100, 5001, 100)) == 50, says="3,000 leaflets, for 395")
    a(8, rounds_to(0.3 / 1.3, "0.23") and rounds_to(2 + 2 * 0.3 / 1.3, "2.5") and rounds_to(0.3 / 1.4, "0.21") and rounds_to(8 + 2 * 0.3 / 1.4, "8.4") and 25 <= (2 * 0.3 / 1.4) * 60 <= 26, says="about $$t \\approx 2.5$$")
    a(9, close(1.75**2, 3.0625) and rounds_to(70 / 3.0625, "22.9") and rounds_to(1 / 3.0625, "0.3265") and rounds_to(25 * 3.0625, "76.6") and rounds_to(76.6 / 3.0625, "25.0"), says="About 76.6 kg")
    a(10, all(math.isclose(math.sqrt(float(x) ** 2), abs(x)) for x in grid) and all(F(x * x - 9, x - 3) == x + 3 for x in grid if x != 3), says="(a) and (d) are the same function")
    q = lambda x, h: (F(1) / (x + h) - F(1) / x) / h  # noqa: E731
    a(11, all(q(x, h) == F(-1) / (x * (x + h)) for x in (1, 2, 5, F(1, 2)) for h in (1, F(1, 10), 3)) and rounds_to(-1 / 4.2, "-0.238") and rounds_to(1 / 2.1, "0.47619") and rounds_to((1 / 2.1 - 0.5) / 0.1, "-0.2381"), says="About −0.238")
    h4 = lambda x: x * x - 4 * x  # noqa: E731
    a(12, all(h4(x + 2) == x * x - 4 for x in range(-9, 10)) and h4(2) == -4 and h4(3) == -3, says="f(x + 2) = x^2 - 4")
    a("paper", 0.5 * 4 + 4 == 6)
    inverse = [(c_, t) for t, c_ in LEAFLET.items()]
    a("code", is_function(LEAFLET.items()) and is_function(inverse) and not is_function([(5.6, 1), (5.5, 0.98), (5.5, 6)]) and sorted(round(240 / k + 15, 2) for k in range(1, 9)) == [45.0, 49.29, 55.0, 63.0, 75.0, 95.0, 135.0, 255.0], says="`([1, 2, 3, 4, 5, 6, 7, 8], [45.0, 49.29, 55.0, 63.0, 75.0, 95.0, 135.0, 255.0])`")


def smooth(points):
    """The smooth curve that the figures draw through data points (monotone cubic interpolation)."""
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    k = len(xs)
    h = [xs[i + 1] - xs[i] for i in range(k - 1)]
    d = [(ys[i + 1] - ys[i]) / h[i] for i in range(k - 1)]
    m = [0.0] * k
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, k - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])

    def f(x):
        i = max(0, min(k - 2, next((j for j in range(k - 1) if x <= xs[j + 1]), k - 2)))
        t = (x - xs[i]) / h[i]
        return (2 * t**3 - 3 * t**2 + 1) * ys[i] + (t**3 - 2 * t**2 + t) * h[i] * m[i] + (-2 * t**3 + 3 * t**2) * ys[i + 1] + (t**3 - t**2) * h[i] * m[i + 1]

    return f


def broken_line(points):
    """The function whose graph joins the points by straight pieces."""

    def f(x):
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if x1 <= x <= x2:
                return y1 + F(y2 - y1, x2 - x1) * (x - x1)
        raise ValueError(x)

    return f


def rate(f, p, q):
    return F(f(q) - f(p), q - p) if not isinstance(f(p), float) else (f(q) - f(p)) / (q - p)


def pair_rates(points):
    return [F(q[1] - p[1]) / F(q[0] - p[0]) for p, q in zip(points, points[1:])]


DAY = [(0, -3), (3, -4), (6, -5), (9, 0), (12, 4), (15, 6), (18, 3), (21, 0), (24, -2)]
RIDE = [(0, 0), (20, 9), (40, 17), (60, 24), (90, 33), (120, 40), (180, 51)]


@page(S + "reading-a-graph/")
def graphs(a):
    T = smooth(DAY)
    hours = [k / 20 for k in range(0, 481)]
    val = dict(DAY)
    a("problem", val[0] == -3 and val[24] == -2 and val[24] - val[0] == 1 and max(val.values()) - min(val.values()) == 11)
    a("step1", close(T(12), 4) and abs(T(17.2) - 4) < 0.1 and max(T(x) for x in hours) < 8, says="about $$t = 17.2$$")
    a("step2", all((T(x) < 0) == (x < 9 or x > 21) for x in hours if x not in (9, 21)) and close(T(9), 0) and close(T(21), 0))
    a("step3", all(T(p) > T(q) for p, q in zip(hours, hours[1:]) if q <= 6 or p >= 15) and all(T(p) < T(q) for p, q in zip(hours, hours[1:]) if p >= 6 and q <= 15))
    a("step4", min(hours, key=T) == 6 and max(hours, key=T) == 15 and close(T(6), -5) and close(T(15), 6) and val[24] == -2)
    a("step5", F(val[12] - val[6], 6) == F(3, 2) and F(val[21] - val[15], 6) == -1)
    rs = pair_rates(DAY)
    a("step6", rounds_to(1 / 24, "0.04") and [round(float(r), 2) for r in rs] == [-0.33, -0.33, 1.67, 1.33, 0.67, -1.0, -1.0, -0.67] and [q[1] - p[1] for p, q in zip(DAY, DAY[1:])] == [-1, -1, 5, 4, 2, -3, -3, -2] and max(rs) == rs[2], says="0.04")
    a("step7", rs[2] > rs[3] > rs[4] > rs[5] and rs[0] <= rs[1] <= rs[2])
    a("why", F(6, 9) * F(3, 2) + F(3, 9) * F(2, 3) == F(11, 9) == F(val[15] - val[6], 9) and rounds_to(11 / 9, "1.22") and rounds_to((1.5 + 2 / 3) / 2, "1.08"), says=["\\frac{11}{9} \\approx 1.22", "1.08"])
    f = lambda x: F(x) ** 3 / 4 - 3 * x  # noqa: E731
    grid = [F(k, 10) for k in range(-40, 41)]
    a(
        "E1",
        f(-2) == 4 and f(2) == -4 and f(4) == 4 and f(-4) == -4 and max(f(x) for x in grid) == 4 and min(f(x) for x in grid) == -4
        and all(f(p) < f(q) for p, q in zip(grid, grid[1:]) if q <= -2 or p >= 2) and all(f(p) > f(q) for p, q in zip(grid, grid[1:]) if p >= -2 and q <= 2)
        and rate(f, -2, 2) == -2 and rate(f, -4, 4) == 1 and rounds_to(math.sqrt(12), "3.46") and close(float(f(F(19, 10))), -3.98525) and close(float(f(F(21, 10))), -3.98475)
        and all((f(x) > 0) == (-math.sqrt(12) < x < 0 or x > math.sqrt(12)) for x in grid if x != 0),
        says=["\\pm\\sqrt{12} \\approx \\pm 3.46", "f(1.9) \\approx -3.985"],
    )
    rr = pair_rates(RIDE)
    a(
        "E2",
        F(24, 60) == F(2, 5) and F(51 - 40, 60) == F(11, 60) and rounds_to(11 / 60, "0.18") and rr == [F(9, 20), F(2, 5), F(7, 20), F(3, 10), F(7, 30), F(11, 60)]
        and rounds_to(7 / 30, "0.23") and rounds_to(3 / 0.35, "8.6") and rounds_to(40 + 3 / 0.35, "48.6") and rounds_to(5 / (11 / 60), "27.3") and round(120 + 5 / (11 / 60)) == 147
        and [q[1] - p[1] for p, q in zip(RIDE, RIDE[1:])] == [9, 8, 7, 9, 7, 11] and close((0.45 + 0.40 + 0.35) / 3, 0.4) and rr[0] * 60 == 27 and 24 * 3 == 72,
        says=["about minute 48.6", "about minute 147"],
    )
    b = [1240, 1225, 1210, 1190, 1150]
    a("E3", b[-1] - b[0] == -90 and F(-90, 4) == F(-45, 2) and rounds_to(90 / 1240 * 100, "7.3") and [q - p for p, q in zip(b, b[1:])] == [-15, -15, -20, -40], says="**Answer:** the number fell by 90")
    g = broken_line([(-5, -1), (-3, 1), (-1, 3), (1, -1), (3, -3), (5, 1), (6, 4)])
    fine = [F(k, 20) for k in range(-100, 121)]
    a(1, g(-1) == 3 and g(1) == -1 and g(4) == -1 and [x for x in fine if g(x) == 1] == [-3, 0, 5] and not [x for x in fine if g(x) == -4] and min(map(g, fine)) == -3 and max(map(g, fine)) == 4, says="(b) $$x = -3$$, 0 or 5")
    zs = [x for x in fine if g(x) == 0]
    a(
        2,
        zs == [-4, F(1, 2), F(9, 2)] and all((g(x) > 0) == (-4 < x < F(1, 2) or x > F(9, 2)) for x in fine) and max(fine, key=g) == 6 and min(fine, key=g) == 3
        and all((g(p) < g(q)) == (q <= -1 or p >= 3) for p, q in zip(fine, fine[1:])) and g(-5) == -1,
        says="(a) −4, 0.5 and 4.5",
    )
    a(3, rate(g, -5, -1) == 1 and rate(g, -1, 3) == F(-3, 2) and rate(g, -3, 5) == 0 and rate(g, -5, 6) == F(5, 11) and rounds_to(5 / 11, "0.45") and rate(g, 3, 5) == 2 and rate(g, -5, 3) == F(-1, 4), says="\\frac{5}{11} \\approx 0.45")
    sq = lambda x: F(x) ** 2  # noqa: E731
    a(4, [rate(sq, 1, q) for q in (3, 2, F(3, 2), F(11, 10))] == [4, 3, F(5, 2), F(21, 10)] and all(rate(sq, 1, 1 + h) == 2 + h for h in (F(1, 7), 2, F(1, 1000))), says="(a) 4, 3, 2.5 and 2.1")
    h = broken_line([(0, 2), (3, 6), (6, 0), (8, -2), (10, 0)])
    other = smooth([(0, 2), (1.2, 2.6), (3, 6), (5, 3.5), (6, 0), (7, -1.7), (8, -2), (9.2, -1.6), (10, 0)])
    tenths = [F(k, 10) for k in range(0, 101)]
    a(
        5,
        [x for x in tenths if h(x) == 0] == [6, 10] and all((h(x) > 0) == (x < 6) for x in tenths) and max(tenths, key=h) == 3 and min(tenths, key=h) == 8
        and rate(h, 0, 10) == F(-1, 5) and h(5) == 2 and close(other(5), 3.5) and all(other(float(p)) < other(float(q)) for p, q in zip(tenths, tenths[1:]) if q <= 3 or p >= 8)
        and all(other(float(p)) > other(float(q)) for p, q in zip(tenths, tenths[1:]) if p >= 3 and q <= 8) and all(close(other(x), y) for x, y in [(0, 2), (3, 6), (6, 0), (8, -2), (10, 0)]),
        says="(d) −0.2",
    )
    a(6, F(18 - 42, 12700 - 12300) == F(-6, 100) and F(51800 - 48200, 12) == 300 and F(900 - 1350, 15) == -30 and F(30, 60) == F(1, 2), says="(a) −0.06 litres per km, (b) 300 inhabitants per year, (c) −30 metres per minute")
    gl = [(1900, F(124, 10)), (1950, F(119, 10)), (1980, F(113, 10)), (2000, F(106, 10)), (2010, F(101, 10)), (2020, F(94, 10))]
    a(7, [r * 1000 for r in pair_rates(gl)] == [-10, -20, -35, -50, -70] and [q[1] - p[1] for p, q in zip(gl, gl[1:])] == [F(-1, 2), F(-3, 5), F(-7, 10), F(-1, 2), F(-7, 10)] and F(gl[-1][1] - gl[0][1], 120) * 1000 == -25, says="(a) −10, −20, −35, −50 and −70 metres per year")
    a(8, F(138 - 86, 8) == F(13, 2) and 86 + 6.5 * 4 == 112 and 86 + 6.5 * 28 == 268 and 86 + 6.5 * 8 == 138, says="(b) 112 cm and 268 cm")
    a(9, 2 * 30 + 8 * 15 == 180 and F(180, 10) == 18 and 20 + 180 == 200 and (30 + 15) / 2 == 22.5 and 20 + 22.5 * 10 == 245 and F(2, 10) * 30 + F(8, 10) * 15 == 18, says="The rate is 18 °C per minute, and the oven is at 200 °C")
    c = {50: 5.9, 70: 5.2, 90: 5.4, 110: 6.3, 130: 7.8}
    a(10, min(c.values()) == 5.2 and min(c, key=c.get) == 70 and close((7.8 - 5.4) / 40, 0.06) and close(40 * 0.06, 2.4), says="(a) 5.2 litres per 100 km, at 70 km per hour")
    A = lambda t: 80 * 2 ** (-t / 2)  # noqa: E731
    B = lambda t: 80 * 2 ** (-t / 6)  # noqa: E731
    a(
        11,
        [A(t) for t in (0, 2, 4, 6, 12)] == [80, 40, 20, 10, 1.25] and rounds_to(A(18), "0.16") and rounds_to(B(2), "63.5") and rounds_to(B(4), "50.4") and [round(B(t), 9) for t in (6, 12, 18)] == [40, 20, 10]
        and close(B(6) / A(6), 4) and close(B(12) / A(12), 16),
        says="B is 4 times as cloudy after 6 hours and 16 times after 12",
    )
    bent = broken_line([(0, 1), (1, -2), (4, 13)])
    a(12, 1 + 3 * 4 == 13 and rate(bent, 0, 4) == 3 and bent(2) == 3 and bent(F(1, 3)) == 0 and bent(F(7, 5)) == 0 and bent(1) < bent(0) and 1 + 3 * 2 == 7, says="(a) and (d) follow")
    a(13, all(rate(lambda x, m=m, c0=c0: m * x + c0, p, q) == m for m, c0, p, q in [(3, 1, 0, 5), (F(-1, 2), 7, -3, 4), (0, 2, 1, 9)]) and all(rate(sq, p, q) == p + q for p, q in [(1, 3), (1, F(11, 10)), (-2, 5), (-3, 3)]) and rate(sq, -3, 3) == 0, says="(c) on the intervals $$[-b, b]$$")
    tables = {"p": [2, 5, 7, 8, 8.5], "q": [100, 60, 36, 21.6, 12.96], "r": [1, 3, 5, 7, 9], "s": [0, -1, -4, -9, -16]}
    diffs = {k: [round(y - x, 6) for x, y in zip(v, v[1:])] for k, v in tables.items()}
    a(
        14,
        diffs == {"p": [3, 2, 1, 0.5], "q": [-40, -24, -14.4, -8.64], "r": [2, 2, 2, 2], "s": [-1, -3, -5, -7]}
        and sorted(diffs["q"]) == diffs["q"] and sorted(diffs["p"], reverse=True) == diffs["p"] and sorted(diffs["s"], reverse=True) == diffs["s"]
        and all(close(y, 0.6 * x) for x, y in zip(tables["q"], tables["q"][1:])) and tables["s"] == [-(x * x) for x in range(5)] and tables["r"] == [2 * x + 1 for x in range(5)],
        says="q: decreasing and convex",
    )
    fast = lambda t: 0.8 * math.exp(-t / 4)  # noqa: E731
    slow = lambda t: 0.8 * math.exp(-t / 24)  # noqa: E731
    a("paper", close(fast(4 * math.log(3.2)), 0.25) and close(slow(24 * math.log(3.2)), 0.25))
    line = broken_line(DAY)
    a("code", [round(float(r), 2) for r in rs] == [-0.33, -0.33, 1.67, 1.33, 0.67, -1.0, -1.0, -0.67] and round(1 / 24, 3) == 0.042 and line(17) == 4 and rounds_to(40 + 3 / 0.35, "48.6") and rounds_to(120 + 5 * 60 / 11, "147.3"), says=["`[48.6]`, `[147.3]` and `[12, 17.0]`", "`0.042` and `[9, 21]`"])


def moved(points, a=1, b=1, h=0, k=0):
    """Key points of y = a f(b (x - h)) + k from the key points of y = f(x)."""
    return [(F(p) / b + h, a * F(q) + k) for p, q in points]


WAVE_KEY = [(0, 0), (4, 2), (6, 3), (9, 2), (12, 1), (18, 0)]


@page(S + "transformations/")
def transformations(a):
    A = smooth([(-30, 0), (0, 0), (2, 0.5), (4, 2), (6, 3), (9, 2), (12, 1), (18, 0), (60, 0)])
    times = [k / 20 for k in range(0, 521)]
    a("problem", close(A(6), 3) and max(times, key=A) == 6 and 0.05 < 0.6 * A(16) < 0.15 and close(0.6 * A(1 + 5), 1.8) and close(A(11 - 5), 3))
    a("step2", [A(t - 5) for t in (5, 9, 11, 14, 17, 23)] == [0, 2, 3, 2, 1, 0])
    a("step4", close(A(2 * 3), 3) and max(times, key=lambda t: A(2 * t)) == 3)
    B = lambda t: 0.6 * A(t - 5)  # noqa: E731
    a(
        "step6",
        moved(WAVE_KEY, a=F(3, 5), h=5) == [(5, 0), (9, F(6, 5)), (11, F(9, 5)), (14, F(6, 5)), (17, F(3, 5)), (23, 0)]
        and all((B(t) > 1.2 + 1e-9) == (9 < t < 14) for t in times if t not in (9, 14)) and max(times, key=B) == 11 and close(B(11), 1.8)
        and all((A(t) > 2 + 1e-9) == (4 < t < 9) for t in times if t not in (4, 9)),
        says="for 5 hours",
    )
    root = lambda x: -2 * math.sqrt(x + 3) + 1  # noqa: E731
    a("step7", [(x, root(x)) for x in (-3, -2, 1)] == [(-3, 1), (-2, -1), (1, -3)] and moved([(0, 0), (1, 1), (4, 2)], a=-2, h=-3, k=1) == [(-3, 1), (-2, -1), (1, -3)] and all(root(x) <= 1 for x in (-3, 0, 5, 100)))
    xs = [F(k, 4) for k in range(-20, 21)]
    even = lambda f: all(f(-x) == f(x) for x in xs if x)  # noqa: E731
    odd = lambda f: all(f(-x) == -f(x) for x in xs if x)  # noqa: E731
    a("step8", even(lambda x: x**4 - 3 * x * x) and odd(lambda x: x**3 + x) and not even(lambda x: x * x + x) and not odd(lambda x: x * x + x) and even(lambda x: x**4 / 8 - x * x) and odd(lambda x: x**3 / 8 - F(3, 2) * x))
    f1 = broken_line([(-2, 0), (0, 2), (2, 1), (4, -1)])
    g1 = lambda x: -2 * f1(x + 1) + 3  # noqa: E731
    grid = [F(k, 10) for k in range(-30, 31)]
    a(
        "E1",
        moved([(-2, 0), (0, 2), (2, 1), (4, -1)], a=-2, h=-1, k=3) == [(-3, 3), (-1, -1), (1, 1), (3, 5)] and [g1(x) for x in (-3, -1, 1, 3)] == [3, -1, 1, 5]
        and max(map(g1, grid)) == 5 and min(map(g1, grid)) == -1 and max(grid, key=g1) == 3 and min(grid, key=g1) == -1 and f1(1) == F(3, 2) and g1(0) == 0,
        says="Its domain is $$[-3, 3]$$ and its range is $$[-1, 5]$$",
    )
    T = smooth(DAY)
    Fm = lambda m: 1.8 * T(m / 60) + 32  # noqa: E731
    a(
        "E2",
        close(Fm(720), 39.2) and close(Fm(900), 42.8) and close(Fm(540), 32) and close(Fm(1260), 32) and close(Fm(360), 23) and rounds_to(-32 / 1.8, "-17.8")
        and close((Fm(720) - Fm(360)) / 360, 0.045) and close(1.5 * 1.8 / 60, 0.045) and close(0.045 * 60, 2.7) and min(Fm(m) for m in range(0, 1441, 5)) >= 23 - 1e-9,
        says=["0.045 \\text{ °F per minute}", "(900,\\ 42.8)"],
    )
    a("E3", 2 * (6 - 6) == 0 and 2 * (36 - 6) == 60 and 2 * (21 - 6) == 30 and F(6, 2) == 3 and 2 * 3 - 6 == 0 and 2 * 33 - 6 == 60 and (6 + 36) / 2 == 21, says="**Answer:** $$g(t) = s\\big(2\\,(t - 6)\\big)$$")
    pt = [(4, -2)]
    a(
        1,
        [moved(pt, k=5), moved(pt, h=3), moved(pt, a=3), moved(pt, b=2), moved(pt, a=-1), moved(pt, b=-1), moved(pt, a=2, h=-1, k=-4), moved(pt, b=2, h=3)]
        == [[(4, 3)], [(7, -2)], [(4, -6)], [(2, -2)], [(4, 2)], [(-4, -2)], [(3, -8)], [(5, -2)]] and 2 * 5 - 6 == 4,
        says="(g) $$(3, -8)$$ (h) $$(5, -2)$$",
    )
    a(2, (4 - 4) ** 2 + 1 == 1 and abs(-2 + 2) - 3 == -3 and -math.sqrt(1) == -1 and F(1, 2 - 1) + 2 == 3 and (2 * F(1, 2)) ** 3 == 1 and math.sqrt(-(-1)) == 1 and all((2 * x) ** 3 == 8 * x**3 for x in xs), says="(d) $$(2, 3)$$")
    a(3, all(3 * (abs(x) - 6) == 3 * abs(x) - 18 for x in xs) and 3 * abs(0) - 6 == -6 and F(1, 2 * (F(7, 2) - 3)) == 1 and (-5 + 5) ** 2 - 2 == -2 and math.sqrt(-(-4)) + 1 == 3, says="(c) $$3\\lvert x \\rvert - 6$$ (d) $$3\\lvert x \\rvert - 18$$")
    key = [(-4, 0), (-2, 3), (0, 1), (2, 2), (4, -2)]
    f4 = broken_line(key)
    a(
        4,
        moved(key, k=-2) == [(-4, -2), (-2, 1), (0, -1), (2, 0), (4, -4)] and moved(key, h=-3) == [(-7, 0), (-5, 3), (-3, 1), (-1, 2), (1, -2)]
        and moved(key, a=-1) == [(-4, 0), (-2, -3), (0, -1), (2, -2), (4, 2)] and moved(key, b=F(1, 2)) == [(-8, 0), (-4, 3), (0, 1), (4, 2), (8, -2)]
        and moved(key, a=F(1, 2), h=1, k=1) == [(-3, 1), (-1, F(5, 2)), (1, F(3, 2)), (3, 2), (5, 0)] and f4(F(4, 2)) == 2 and F(1, 2) * f4(5 - 1) + 1 == 0,
        says="(e) domain $$[-3, 5]$$, range $$[0, 2.5]$$",
    )
    a(
        5,
        even(lambda x: x**4 - 3 * x * x) and odd(lambda x: x**3 + x) and not even(lambda x: x * x + x) and not odd(lambda x: x * x + x) and even(abs) and even(lambda x: 1 / (x * x))
        and not even(lambda x: 2 * x + 1) and not odd(lambda x: 2 * x + 1) and odd(lambda x: x * abs(x)) and even(lambda x: 5) and (4 + 2, 4 - 2) == (6, 2) and (2 * 2 + 1, -4 + 1) == (5, -3),
        says="Odd: (b), (g)",
    )
    v = lambda c: 331 + F(6, 10) * c  # noqa: E731
    w = lambda fahr: v(F(fahr - 32) / F(18, 10))  # noqa: E731
    a(6, all(w(x) == 331 + F(x - 32, 3) for x in (32, 68, 0, 100)) and w(32) == 331 and w(68) == 343 == v(20) and rounds_to(float(v(F(18, 10) * 32 + 32)), "384.8") and F(6, 10) / F(18, 10) == F(1, 3), says="(b) 331 and 343 metres per second")
    a(7, 12 - 9 == 3 and 9 + 8 == 17 and F(27, 2) - F(21, 2) == 3 and 1.25 * 240 == 300 and 10.5 + 8 == 18.5 and 13.5 - 12 == 1.5, says="maximum 300 at $$c = 13.5$$")
    a(8, [F(p - 62, 8) for p in (62, 54, 70, 78)] == [0, -1, 1, 2] and all(8 * (z + F(31, 4)) == 8 * z + 62 for z in xs) and F(70, 8) - F(31, 4) == 1, says="(c) $$z = 2$$")
    a(9, 2 * 5 - 6 == 4 and 2 * 8 - 6 == 10 and moved([(4, 5)], b=2, h=3) == [(5, 5)] and F(4 + 6, 2) == 5, says="the point is $$(5, 5)$$")
    a(10, all(x * x - 6 * x + 5 == (x - 3) ** 2 - 4 for x in xs) and all(-2 * x * x + 8 * x - 3 == -2 * (x - 2) ** 2 + 5 for x in xs) and [x for x in range(-9, 10) if x * x - 6 * x + 5 == 0] == [1, 5], says="(b) $$-2\\,(x - 2)^2 + 5$$")
    a(
        11,
        (-3 + 2, 6 + 2, -1 + 2, 4 + 2, 2 + 2) == (-1, 8, 1, 6, 4) and (3 * -2, 3 * 5) == (-6, 15) and (F(-3, 2), F(6, 2), F(-1, 2), F(4, 2), F(2, 2)) == (F(-3, 2), 3, F(-1, 2), 2, 1)
        and (-5, 2) == (-(5), -(-2)) and (-2 + 1, 5 + 1) == (-1, 6),
        says="Two entries cannot be decided",
    )
    d = lambda t: 9 * t  # noqa: E731
    P = lambda t: 2 * d(F(t, 4))  # noqa: E731
    sq = lambda x: F(x) ** 2  # noqa: E731
    a(12, P(4) - P(0) == 18 and F(P(8) - P(0), 8) == F(9, 2) and 2 * F(1, 4) * 9 == F(9, 2) and all(rate(lambda x, b=b: sq(b * x), F(1, b), F(3, b)) == b * rate(sq, 1, 3) for b in (2, 5, F(1, 4))), says="(c) 4.5 centimetres per second")
    cube = lambda x: (x + 1) ** 3  # noqa: E731
    a(13, all((cube(x) + cube(-x)) / 2 == 3 * x * x + 1 and (cube(x) - cube(-x)) / 2 == x**3 + 3 * x for x in xs) and cube(2) == 27 and cube(-2) == -1 and (27 - 1) / 2 == 13 and (27 + 1) / 2 == 14, says="$$E(x) = 3x^2 + 1$$ and $$O(x) = x^3 + 3x$$")
    batch = [2, 4, 6, 8]
    mu = F(sum(batch), 4)
    var = sum((x - mu) ** 2 for x in batch) / 4
    z = [(x - mu) / math.sqrt(var) for x in batch]
    y = [2 * v_ + 10 for v_ in z]
    a("paper", mu == 5 and var == 5 and rounds_to(math.sqrt(5), "2.236") and [round(v_, 3) for v_ in z] == [-1.342, -0.447, 0.447, 1.342] and [round(v_, 3) for v_ in y] == [7.317, 9.106, 10.894, 12.683] and close(sum(y) / 4, 10), says="7.317")
    a("code", moved(WAVE_KEY, a=F(3, 5), h=5)[2] == (11, F(9, 5)), says=["`[(5.0, 0.0), (9.0, 1.2), (11.0, 1.8), (14.0, 1.2), (17.0, 0.6), (23.0, 0.0)]`", "`[(-3.0, 3), (-1.0, -1), (1.0, 1), (3.0, 5)]`", "`[(5.0, 5)]`", "`10.0 2.0`"])


@page(S + "composing-functions/")
def composing(a):
    v = lambda p: p - 20  # noqa: E731
    s = lambda p: F(3, 4) * p  # noqa: E731
    prices = [F(k) for k in (20, 35, 80, 199, 300)]
    a("problem", s(v(80)) == 45 and v(s(80)) == 40)
    a("step2", all(s(v(p)) == F(3, 4) * p - 15 and v(s(p)) == F(3, 4) * p - 20 and s(v(p)) - v(s(p)) == 5 for p in prices) and F(9, 10) * F(3, 4) == F(3, 4) * F(9, 10))
    a("step3", (3 * 5 + 2, 3 * (5 + 2), (5 + 2) * 15, 4 * 5 + 2) == (17, 21, 105, 22))
    g4, f4 = {1: 3, 2: 1, 3: 4, 4: 6}, {1: 5, 2: 8, 3: 2, 4: 9}
    a("step4", f4[g4[1]] == 2 and f4[1] == 5 and 5 not in g4)
    xs = [F(k, 3) for k in range(-12, 13)]
    a("step5", all((3 * x - 2) ** 2 + 1 == 9 * x * x - 12 * x + 5 and 3 * (x * x + 1) - 2 == 3 * x * x + 1 for x in xs) and (36 - 24 + 5, 12 + 1) == (17, 13))
    a("step6", math.sqrt((-4) ** 2) == 4 and all(close(math.sqrt(x) ** 2, x) for x in (0, 1, 2.5, 9)))
    a("step8", F(3, 4) ** 2 == F(9, 16) and 1 - 0.5625 == 0.4375)
    a("why", all(2 * (3 * x + 5) + 7 == 6 * x + (2 * 5 + 7) and 3 * (2 * x + 7) + 5 == 6 * x + (3 * 7 + 5) for x in xs))
    f1 = lambda x: 1 / (x - 2)  # noqa: E731
    a("E1", close(f1(math.sqrt(9)), 1) and close(math.sqrt(f1(6)), 0.5) and math.sqrt(4) - 2 == 0 and f1(1) == -1 and close(1 / (math.sqrt(1) - 2), -1), says="on $$[0, 4) \\cup (4, \\infty)$$")
    h = lambda t: 5 * t  # noqa: E731
    T = lambda hh: 15 - F(65, 10000) * hh  # noqa: E731
    vs = lambda TT: 331 + F(6, 10) * TT  # noqa: E731
    ts = [F(k) for k in (0, 1, 600, 1234, 2200)]
    a(
        "E2",
        all(T(h(t)) == 15 - F(325, 10000) * t and vs(T(h(t))) == 340 - F(195, 10000) * t for t in ts) and vs(T(h(600))) == F(3283, 10) and h(600) == 3000 and T(3000) == F(-9, 2)
        and 5 * F(-65, 10000) * F(6, 10) == F(-195, 10000) and F(11000, 5) == 2200 and rounds_to(2200 / 60, "36.7"),
        says=["340 - 0.0195\\,t", "328.3"],
    )
    C = lambda c: F(18, 10) * c + 32  # noqa: E731
    R = lambda c: math.floor(c + F(1, 2))  # noqa: E731
    D = lambda fahr: fahr >= F(1004, 10)  # noqa: E731
    readings = [F(k, 10) for k in range(350, 420)]
    a(
        "E3",
        C(F(376, 10)) == F(9968, 100) and not D(C(F(376, 10))) and R(F(376, 10)) == 38 and C(38) == F(1004, 10) and D(C(R(F(376, 10))))
        and [c for c in readings if D(C(c)) != D(C(R(c)))] == [F(k, 10) for k in (375, 376, 377, 378, 379)] and C(37) == F(986, 10) and C(F(382, 10)) == F(10076, 100),
        says="from 37.5 to 37.9 °C",
    )
    f, g = {1: 3, 2: 1, 3: 4, 4: 2}, {1: 2, 2: 4, 3: 3, 4: 7}
    a(1, (f[g[1]], g[f[1]], f[f[2]], g[g[3]], g[f[4]]) == (1, 3, 3, 3, 4) and g[4] not in f, says="(a) 1 (b) 3 (c) 3 (d) 3 (e) not defined (f) 4")
    f2 = lambda x: 2 * x + 3  # noqa: E731
    g2 = lambda x: x * x - 1  # noqa: E731
    r1, r2 = (-12 + math.sqrt(88)) / 4, (-12 - math.sqrt(88)) / 4
    a(
        2,
        f2(g2(2)) == 9 and g2(f2(2)) == 48 and all(f2(g2(x)) == 2 * x * x + 1 and g2(f2(x)) == 4 * x * x + 12 * x + 8 and f2(f2(x)) == 4 * x + 9 for x in xs)
        and rounds_to(r1, "-0.65") and rounds_to(r2, "-5.35") and close(f2(g2(r1)), g2(f2(r1))) and close(f2(g2(r2)), g2(f2(r2))),
        says="(c) $$4x + 9$$",
    )
    a(3, ((2 + 3) ** 2, 2**2 + 3, 2**2 * (2 + 3), 2**2 + 2 + 3) == (25, 7, 20, 9), says="(a) $$(x + 3)^2$$, 25")
    a(4, all(F(1) / (F(1) / x - 1) == x / (1 - x) for x in xs if x not in (0, 1)) and F(2, 1 - 2) == -2 and math.sqrt((-3) ** 2) == 3 and close(5 - math.sqrt(4), 3), says="(d) $$\\frac{x}{1 - x}$$ for $$x \\neq 0$$ and $$x \\neq 1$$")
    a(5, (math.sqrt(4) + 1) ** 3 == 27 and F(1, (0 + 4) ** 2) == F(1, 16) and (3 * 3 - 7) ** 5 == 32 and abs(2 * -2 - 1) + 6 == 11, says="(e) a root, then plus 1, then a cube")
    ff = broken_line([(-4, 2), (-2, -2), (0, 0), (2, 2), (4, 0)])
    gg = broken_line([(-4, -3), (-2, 1), (0, 2), (2, 0), (4, -4)])
    grid = [F(k, 4) for k in range(-16, 17)]
    a(6, (ff(gg(-2)), gg(ff(-2)), ff(gg(0)), gg(ff(4))) == (1, 1, 2, 2) and [x for x in grid if ff(gg(x)) == 0] == [-4, F(-5, 2), 2, F(7, 2)] and [x for x in grid if ff(x) == 0] == [-3, 0, 4] and max(map(gg, grid)) == 2, says="(b) $$x = -4$$, $$x = -2.5$$, $$x = 2$$ or $$x = 3.5$$")
    area = lambda t: math.pi * (50 * math.sqrt(t)) ** 2  # noqa: E731
    a(7, all(close(area(t), 2500 * math.pi * t) for t in (0.5, 1, 4, 9)) and round(area(4)) == 31416 and rounds_to(8 / math.pi, "2.55") and round(0.55 * 60) == 33 and (150 - 50) / 8 == 12.5 and round(2500 * math.pi) == 7854 and rounds_to(50 * math.sqrt(2.55), "79.8"), says="(c) after about 2.55 hours")
    Tx = lambda p: F(108, 100) * p  # noqa: E731
    Dx = lambda p: F(85, 100) * p  # noqa: E731
    Vx = lambda p: p - 5  # noqa: E731
    import itertools

    finals = {names: fns[2][1](fns[1][1](fns[0][1](F(100)))) for fns in itertools.permutations([("T", Tx), ("D", Dx), ("V", Vx)]) for names in ["".join(n_ for n_, _ in fns)]}
    a(
        8,
        Tx(Dx(100)) == Dx(Tx(100)) == F(918, 10) and Tx(Vx(100)) - Vx(Tx(100)) == F(-4, 10) and min(finals, key=finals.get) == "DVT" and finals["DVT"] == F(864, 10)
        and max(finals, key=finals.get) == "TVD" and finals["TVD"] == F(8755, 100) and finals["TDV"] == finals["DTV"] == F(868, 10) and finals["VTD"] == finals["VDT"] == F(8721, 100),
        says="lowest 86.40",
    )
    a(9, all(F(2, 100) * (30 * x) ** 2 == 18 * x * x for x in xs) and 18 * 1.5**2 == 40.5 and rounds_to(math.sqrt(200 / 18), "3.33") and rounds_to(200 / 18, "11.11") and 0.02 * 45**2 == 40.5, says="(b) 40.5 ml")
    a(10, rounds_to(math.sqrt(40 / 4.9), "2.86") and rounds_to(math.sqrt(30 / 4.9), "2.47") and rounds_to(math.sqrt(15 / 4.9), "1.75") and 30 - 35 == -5, says="$$0 \\le h \\le 30$$ in the situation")
    nx = lambda x: F(1, 2) * x + 3  # noqa: E731
    a(11, all(nx(nx(x)) == F(1, 4) * x + F(9, 2) and nx(nx(nx(x))) == F(1, 8) * x + F(21, 4) for x in xs) and [nx(0), nx(3), nx(F(9, 2)), nx(F(21, 4))] == [3, F(9, 2), F(21, 4), F(45, 8)] and nx(6) == 6, says="(b) 3, 4.5, 5.25 and 5.625 mg")
    a(12, all(-2 * (-x) == 2 * x and 3 * (-x) ** 2 + 1 == 3 * x**2 + 1 for x in xs) and all((p_ < q_) == (2 * p_ < 2 * q_) for p_ in xs for q_ in xs), says="Two turns of the order cancel")
    fl = lambda x: 2 * x - 3  # noqa: E731
    gl = lambda x: 5 * x - 12  # noqa: E731
    a(13, all(fl(gl(x)) == gl(fl(x)) == 10 * x - 27 for x in xs) and fl(3) == 3 and gl(3) == 3 and -20 * (F(3, 4) - 1) == 5, says="$$g(x) = 5x - 12$$")
    rows = [(x1, x2, max(0, x1 + x2), max(0, x1 + x2 - 1)) for x1 in (0, 1) for x2 in (0, 1)]
    a("paper", [h1 - 2 * h2 for _, _, h1, h2 in rows] == [0, 1, 1, 0] and [(h1, h2) for _, _, h1, h2 in rows] == [(0, 0), (1, 0), (1, 0), (2, 1)])
    seq = [0.0]
    for _ in range(12):
        seq.append(0.5 * seq[-1] + 3)
    a("code", [round(x, 3) for x in seq][5:] == [5.812, 5.906, 5.953, 5.977, 5.988, 5.994, 5.997, 5.999], says=["`45.0 40.0`", "`[5.0, 5.0, 5.0, 5.0]`", "`False True`"])


@page(S + "inverse-functions/")
def inverses(a):
    xs = [F(k, 3) for k in range(-12, 13)]
    V = lambda T: F(1, 2) + F(1, 100) * T  # noqa: E731
    Vinv = lambda v: (v - F(1, 2)) / F(1, 100)  # noqa: E731
    a("problem", Vinv(F(73, 100)) == 23 and V(23) == F(73, 100) and [V(T) for T in (0, 10, 20, 23, 30)] == [F(k, 100) for k in (50, 60, 70, 73, 80)])
    a("step3", all((3 * x - 5 + 5) / 3 == x for x in xs) and 3 * 4 - 5 == 7)
    f4 = lambda x: (2 * x + 1) / (x - 3)  # noqa: E731
    g4 = lambda y: (3 * y + 1) / (y - 2)  # noqa: E731
    a("step4", f4(F(4)) == 9 and g4(F(9)) == 4 and all(g4(f4(x)) == x for x in xs if x != 3) and all(f4(g4(y)) == y for y in xs if y != 2))
    a("step5", V(-40) == F(1, 10) and V(125) == F(175, 100) and Vinv(F(23, 10)) == 180 and math.sqrt((-3) ** 2) == 3)
    a("step7", all((2 + math.sqrt(y + 4)) ** 2 - 4 * (2 + math.sqrt(y + 4)) - y < 1e-9 and abs((2 - math.sqrt(y + 4)) ** 2 - 4 * (2 - math.sqrt(y + 4)) - y) < 1e-9 for y in (-4, -3, 0, 5, 12)))
    a("step8", F(4, 2) == 2 and F(1, 2 * 4) == F(1, 8))
    a("wrong", F(125, 100) * F(75, 100) == F(9375, 10000) and 1 - 1 / F(125, 100) == F(1, 5) and F(7, 3) + 5 != 4)
    f1 = lambda x: math.sqrt(2 * x - 6) + 1  # noqa: E731
    g1 = lambda y: ((y - 1) ** 2 + 6) / 2  # noqa: E731
    a("E1", f1(5) == 3 and g1(3) == 5 and g1(0) == 3.5 and f1(3.5) == 2 and all(close(f1(g1(y)), y) for y in (1, 1.5, 4, 9)) and all(close(g1(f1(x)), x) for x in (3, 4, 7.5)), says="with the domain $$[1, \\infty)$$ and the range $$[3, \\infty)$$")
    h = lambda x: 0.01 * (x - 100) ** 2 + 5  # noqa: E731
    left = lambda y: 100 - 10 * math.sqrt(y - 5)  # noqa: E731
    right = lambda y: 100 + 10 * math.sqrt(y - 5)  # noqa: E731
    a(
        "E2",
        h(50) == 30 and h(150) == 30 and h(100) == 5 and h(0) == 105 and h(200) == 105 and left(30) == 50 and right(30) == 150 and rounds_to(left(55), "29.3") and rounds_to(right(55), "170.7")
        and rounds_to(10 * math.sqrt(50), "70.7") and rounds_to(10 * math.sqrt(105), "102.5") and rounds_to(h(29.3), "55.0") and all(close(h(left(y)), y) and close(h(right(y)), y) for y in (5, 30, 77, 105)),
        says=["at 29.3 m or at 170.7 m", "$$5 \\le y \\le 105$$"],
    )
    r = lambda c: 10 * c / (c + 2)  # noqa: E731
    back = lambda y: 2 * y / (10 - y)  # noqa: E731
    a(
        "E3",
        [round(back(y), 2) for y in (4.9, 5.0, 5.1)] == [1.92, 2.0, 2.08] and [round(back(y), 1) for y in (9.4, 9.5, 9.6)] == [31.3, 38.0, 48.0] and round(back(10.1)) == -202
        and rounds_to(back(6.55), "3.80") and rounds_to(10 * back(6.45), "36.3") and rounds_to(10 * back(6.65), "39.7") and r(2) == 5 and r(38) == 9.5 and rounds_to(r(3.8), "6.55")
        and all(close(back(r(c)), c) and close(10 - 20 / (c + 2), r(c)) for c in (0, 0.5, 2, 38, 400)) and rounds_to(0.08 / 2 * 100, "4") and rounds_to((39.7 - 36.3) / 2, "1.7"),
        says=["between 31 and 48", "known to about 1.7 up or down"],
    )
    f = {1: 4, 2: 7, 3: 1, 4: 9, 5: 3}
    g = {1: 5, 2: 3, 3: 5, 4: 2, 5: 8}
    fi = {v: k for k, v in f.items()}
    a(1, is_function(list(fi.items())) and len(set(g.values())) < 5 and (fi[7], fi[1], fi[f[4]], f[fi[3]]) == (2, 3, 4, 3) and 5 not in fi and f[5] == 3 and fi[fi[4]] == 3, says="(a) only f, (b) 2, 3, 4 and 3, (c) not defined, (d) $$x = 3$$, (e) 3")
    cbrt = lambda v: math.copysign(abs(v) ** (1 / 3), v)  # noqa: E731
    fd = lambda x: (3 * x - 1) / (x + 2)  # noqa: E731
    gd = lambda y: (2 * y + 1) / (3 - y)  # noqa: E731
    a(
        2,
        all((4 * x - 7 + 7) / 4 == x for x in xs) and all(close(cbrt((2 * x**3 + 1 - 1) / 2), x) for x in (-2.0, -0.5, 0.0, 1.5, 2.0)) and all(1 / (1 / (x + 4)) - 4 == x for x in xs if x != -4)
        and all(gd(fd(x)) == x for x in xs if x != -2) and all(fd(gd(y)) == y for y in xs if y != 3) and all(close((5 - (5 - math.sqrt(x))) ** 2, x) for x in (0, 1, 9, 30)) and fd(F(1)) == F(2, 3)
        and (5 - 7) ** 2 == 4 and 5 - math.sqrt(4) == 3 and 2 * 2**3 + 1 == 17 and F(1, -2 + 4) == F(1, 2),
        says="(d) $$\\frac{2y + 1}{3 - y}$$, $$y \\neq 3$$",
    )
    a(3, (-2) ** 2 + 1 == 2**2 + 1 == 5 and abs(0 - 2) == abs(4 - 2) == 2 and [x * x for x in (-3, -2, -1)] == [9, 4, 1], says="(a) no (b) yes (c) no (d) yes (e) no (f) yes (g) yes")
    pts = [(-4, -3), (-1, -1), (1, 0), (2, 2), (4, 3)]
    ff = broken_line(pts)
    inv = broken_line([(y, x) for x, y in pts])
    a(4, (inv(2), inv(0), inv(-1)) == (2, 1, -1) and inv(-2) == F(-5, 2) and inv(F(5, 2)) == 3 and ff(F(-5, 2)) == -2 and ff(3) == F(5, 2) and rate(inv, 0, 2) == F(1, 2) and rate(ff, 1, 2) == 2 and rate(ff, -4, -1) == F(2, 3) and rate(ff, 2, 4) == F(1, 2), says="(b) −2.5 and 3")
    a(5, all(F(1, 2) * (2 * x + 6) - 3 == x and 2 * (x / 2 - 3) + 6 == x and 5 - (5 - x) == x and (3 * x - 5) / 3 + 5 == x + F(10, 3) for x in xs) and close(cbrt((3 - 1) ** 3) - 1, 1) and F(7, 3) + 5 == F(22, 3), says="(b) false, the inverse is $$\\sqrt[3]{x} + 1$$")
    f6 = lambda x: x * x + 6 * x  # noqa: E731
    a(6, f6(0) == f6(-6) == 0 and all(x * x + 6 * x == (x + 3) ** 2 - 9 for x in xs) and -3 + math.sqrt(16) == 1 and -3 - math.sqrt(16) == -7 and f6(1) == f6(-7) == 7 and all(close(f6(-3 + math.sqrt(y + 9)), y) and close(f6(-3 - math.sqrt(y + 9)), y) for y in (-9, -5, 0, 7, 40)), says="(d) 1 and −7")
    E = lambda d: F(92, 100) * (d - 3)  # noqa: E731
    B = lambda e: F(104, 100) * (e - 3)  # noqa: E731
    Einv = lambda e: e / F(92, 100) + 3  # noqa: E731
    a(
        7,
        rounds_to(float(Einv(500)), "546.48") and E(500) == F(45724, 100) and rounds_to(float(B(E(500))), "472.41") and rounds_to(500 - float(B(E(500))), "27.59") and Einv(E(500)) == 500 and rounds_to(1 / 0.92, "1.087")
        and all(B(E(d)) == F(9568, 10000) * d - F(59904, 10000) for d in (F(3), F(500), F(1234))) and rounds_to(0.9568 * 500, "478.40") and rounds_to(float(E(F(54648, 100))), "500.00") and rounds_to(500 / 0.92, "543.48"),
        says=["(b) 546.48 dollars", "(c) 472.41 dollars"],
    )
    a(8, F(24) / F(3, 2) == 16 and (24 - 9) / F(3, 2) == 10 and -1 / F(3, 2) == F(-2, 3) and F(2, 3) * 60 == 40 and rounds_to((24 - 26) / 1.5, "-1.33") and 24 - F(3, 2) * 10 == 9, says="(c) 10 hours")
    rad = lambda vol: (3 * vol / (4 * math.pi)) ** (1 / 3)  # noqa: E731
    a(9, rounds_to(150 / (4 * math.pi), "11.94") and rounds_to(rad(50), "2.29") and rounds_to(2 ** (1 / 3), "1.26") and close(rad(100) / rad(50), 2 ** (1 / 3)) and rounds_to(1.1**3, "1.331") and rounds_to(4 / 3 * math.pi * 2.285**3, "49.97"), says="(b) about 2.29 m")
    phi = math.radians(48)
    day = [round(24 / math.pi * math.acos(-math.tan(phi) * math.tan(math.radians(-23.44 * math.cos(2 * math.pi * m / 12)))), 1) for m in range(13)]
    a(10, day == [8.2, 8.8, 10.2, 12.0, 13.8, 15.2, 15.8, 15.2, 13.8, 12.0, 10.2, 8.8, 8.2] and day.count(13.8) == 2 and day[:12].count(15.8) == 1 and day[:12].count(8.2) == 1 and max(day) < 16.5 and all(day[k] > day[k + 1] for k in range(6, 12)), says="(a) cannot be decided: 21 April or 21 August")
    f11 = lambda x: (2 * x + 3) / (x - 2)  # noqa: E731
    a(11, all(f11(f11(x)) == x for x in xs if x != 2) and f11(F(3)) == 9 and f11(F(9)) == 3 and all(-(-x + 4) + 4 == x for x in xs), says="every line $$f(x) = -x + c$$")
    odd = lambda x: x**3 - x  # noqa: E731
    a(12, odd(0) == odd(1) == odd(-1) == 0 and all(odd(-x) == -odd(x) for x in xs), says="(c) false")
    f13 = lambda x: x**3 + x  # noqa: E731
    lo, hi = 1.0, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f13(mid) < 5 else (lo, mid)
    a(13, (f13(2), f13(0), f13(-1), f13(3)) == (10, 0, -2, 30) and [round(f13(x), 3) for x in (1.5, 1.6, 1.51, 1.52, 1.515)] == [4.875, 5.696, 4.953, 5.032, 4.992] and rounds_to(lo, "1.52") and rounds_to(lo, "1.516") and rounds_to(f13(1.516), "5.0002"), says="(c) about 1.52")
    enc = lambda M: M**3 % 33  # noqa: E731
    dec = lambda C: C**7 % 33  # noqa: E731
    a("paper", enc(4) == 31 and dec(31) == 4 and 64 == 33 + 31 and 31**2 == 961 == 29 * 33 + 4 and 16 * 4 * 31 == 1984 == 60 * 33 + 4 and [enc(M) for M in range(2, 11)] == [8, 27, 31, 26, 18, 13, 17, 3, 10]
      and sorted(map(enc, range(33))) == list(range(33)) and all(dec(enc(M)) == M and enc(dec(M)) == M for M in range(33)) and 47 * 59 == 2773 and (17 * 157) % (46 * 58) == 1 and (3 * 7) % 20 == 1)
    a("code", rounds_to(left(55), "29.29") and rounds_to(right(55), "170.71") and h(180) == 69, says=["`1.516`", "`[1.92, 2.0, 2.08]`", "`[31.33, 38.0, 48.0]`", "29.29 170.71"])


@page(S + "polynomial-functions/")
def polynomials(a):
    xs = [F(k, 2) for k in range(-16, 17)]
    V = lambda s: s * s * (300 - 4 * s)  # noqa: E731
    a("problem", [V(s) for s in (10, 50, 60, 70, 75)] == [26000, 250000, 216000, 98000, 0] and all(V(s) == -4 * s**3 + 300 * s * s == 4 * s * s * (75 - s) for s in xs) and V(5) == 7000 and 300 * 25 == 7500 and 4 * 75**2 == 22500)
    f = lambda x: x**3 - 6 * x * x - 40 * x  # noqa: E731
    a("step2", 0.5**2 == 0.25 and rounds_to(0.5**6, "0.016") and 2**6 == 64)
    a("step3", [f(x) for x in (10, 100, 1000, -100)] == [0, 936000, 993960000, -1056000] and rounds_to(936000 / 1e6, "0.936") and rounds_to(993960000 / 1e9, "0.994") and rounds_to(1056000 / 1e6, "1.056"))
    a("step4", all(f(x) == x * (x - 10) * (x + 4) for x in xs))
    a("step5", [f(x) for x in (-5, -1, 1, 11)] == [-75, 33, -45, 165] and all((f(x) > 0) == (-4 < x < 0 or x > 10) for x in [F(k, 2) for k in range(-30, 40)]))
    a("step8", -2 * (0 + 2) * (0 - 5) == 20)
    q4 = lambda x: -F(1, 4) * (x + 3) * (x - 1) ** 2 * (x - 4)  # noqa: E731
    a("E1", [q4(x) for x in (-4, 0, 2, 5, -2, -1, 3)] == [-50, 3, F(5, 2), -32, F(27, 2), 10, 6] and all((q4(x) > 0) == (-3 < x < 4 and x != 1) for x in xs), says="positive exactly on $$(-3, 1) \\cup (1, 4)$$")
    d = lambda x: -0.2 * x * x * (4 - x) * (6 - x)  # noqa: E731
    a(
        "E2",
        [round(d(x), 2) for x in (1, 2, 2.3, 2.5, 3)] == [-3.0, -6.4, -6.65, -6.56, -5.4] and d(0) == 0 and d(4) == 0 and rounds_to(d(7), "-29.4") and all(d(k / 100) < 0 for k in range(1, 400))
        and min(range(1, 400), key=lambda k: d(k / 100)) in range(225, 236) and rounds_to(-min(d(k / 100) for k in range(1, 400)), "6.7"),
        says=["about 2.3 m from the wall, by about 6.7 mm"],
    )
    p = lambda t: F(1, 6) * t**3 - F(3, 2) * t * t + F(16, 3) * t + 10  # noqa: E731
    a(
        "E3",
        [p(t) for t in range(8)] == [10, 14, 16, 17, 18, 20, 24, 31] and p(10) == 80 and rounds_to(1000 / 6, "166.67") and rounds_to(160 / 3, "53.33") and p(-3) == -24 and rounds_to(float(p(F(3, 2))), "15.2")
        and 17 + F(1, 2) == F(35, 2) and 17 + F(3, 4) == F(71, 4),
        says=["forecasts 8,000 members for year 10", "levels off at about 1,800"],
    )
    a(1, all((x - 1) * (x + 2) ** 2 == x**3 + 3 * x * x - 4 for x in xs) and (-2) ** 2 == 4 and (-1) * 2**2 == -4, says="(d) 3, 1, −4")
    a(2, rounds_to(50000 ** (1 / 3), "36.8") and 0.01 * 10**4 - 500 * 10 == -4900 and 0.01 * 100**4 - 500 * 100 == 950000, says="(f) from about $$x = 37$$")
    a(3, all((x * x - 4) * (x - 2) == (x - 2) ** 2 * (x + 2) and x**3 - 9 * x == x * (x - 3) * (x + 3) and x**4 - 5 * x * x + 4 == (x - 1) * (x + 1) * (x - 2) * (x + 2) for x in xs), says="(c) 2 touches, −2 crosses")
    f4 = lambda x: F(1, 2) * (x + 2) ** 2 * (x - 3)  # noqa: E731
    a(4, [f4(F(x)) for x in (0, 1, 2)] == [-6, -9, -8] and rounds_to(float(f4(F(3, 2))), "-9.19") and min([F(k, 100) for k in range(-200, 300)], key=f4) in (F(133, 100), F(134, 100)) and rounds_to(float(f4(F(4, 3))), "-9.26"), says="touches at −2, crosses at 3")
    a(5, F(1, 2) * 1 * (1 - 2) * (1 + 2) == F(-3, 2), says="(1) B, (2) D, (3) C, (4) A")
    f6 = lambda x: F(1, 2) * (x + 1) * (x - 2) ** 2  # noqa: E731
    a(6, f6(0) == 2 and f6(3) == 2 and f6(-2) == -8, says="(b) 2 and −8")
    tank = lambda h: math.pi / 3 * h * h * (3 - h)  # noqa: E731
    a(
        7,
        [round(tank(h), 2) for h in (0.5, 1, 1.5, 2)] == [0.65, 2.09, 3.53, 4.19] and [round(100 * tank(h) / tank(2), 1) for h in (0.5, 1, 1.5)] == [15.6, 50.0, 84.4] and tank(3) == 0 and rounds_to(tank(4), "-16.8")
        and all(close(tank(h) / tank(2), h * h * (3 - h) / 4) for h in (0.3, 1.1, 1.9)),
        says="(d) 15.6% full",
    )
    A = lambda n: 2 * n * n + 300 * n  # noqa: E731
    B = lambda n: F(1, 100) * n**3  # noqa: E731
    a(8, A(100) == 50000 and B(100) == 10000 and A(1000) == 2300000 and B(1000) == 10000000 and all(B(n) - A(n) == F(1, 100) * n * (n - 300) * (n + 100) for n in range(0, 700, 7)) and A(300) == B(300) == 270000 and all((B(n) < A(n)) == (n < 300) for n in range(1, 900)), says="B is faster below $$n = 300$$ and A above it")
    h9 = lambda x: F(1, 16) * x * x * (6 - x)  # noqa: E731
    a(9, h9(4) == 2 and [round(float(h9(F(x))), 2) for x in (1, 2, 3, 5)] == [0.31, 1.0, 1.69, 1.56] and rounds_to(float(h9(F(7, 2))), "1.91") and rounds_to(float(h9(F(9, 2))), "1.90") and rounds_to(float(h9(2) - h9(1)) * 100, "69"), says="(b) $$a = \\frac{1}{16}$$")
    a(10, 2 * 6 * 2 == 24 and 2 * 36 * 2 == 144 and 2 * 6 * 2 * 26 == 624 and 2 * 1 * -3 * 1 == -6, says="24, 144 and 624 are all possible")
    a(11, (-1) ** 3 + (-1) + 1 == -1 and all(x**4 + 1 >= 1 for x in xs) and [x for x in xs if (x - 1) ** 2 * (x + 2) == 0] == [-2, 1], says="$$x^4 + 1$$, and $$x^4$$")
    c12 = lambda x: x**3 - 3 * x  # noqa: E731
    a(12, (c12(-1), c12(0), c12(1)) == (2, 0, -2), says="(a) 5")
    P = lambda x: 2 * (x - 1) * (x - 3)  # noqa: E731
    Q = lambda x: -2 * x * (x - 3)  # noqa: E731
    R = lambda x: 2 * x * (x - 1)  # noqa: E731
    a(13, (P(0), P(1), P(3), Q(0), Q(1), Q(3), R(0), R(1), R(3)) == (6, 0, 0, 0, 4, 0, 0, 0, 12) and all(F(5, 6) * P(x) + F(3, 4) * Q(x) + F(11, 12) * R(x) == 2 * x * x - 4 * x + 5 for x in xs), says="(c) $$f(x) = 2x^2 - 4x + 5$$")
    sh = lambda x: 7 + 3 * x + 2 * x * x  # noqa: E731
    a("paper", [sh(x) for x in range(1, 6)] == [12, 21, 34, 51, 72] and (F(6, 2), F(3, -1), F(2, 2)) == (3, -3, 1) and 3 * 12 - 3 * 21 + 34 == 7 and all(12 + 9 * (x - 1) + 5 * (x - 1) * (x - 2) == (12 if x == 1 else 21) for x in (1, 2)))
    a("code", True, says=["`[26000, 125000, 224000, 250000, 216000, 98000, 0]`", "`[-0.25, 0.75, 2.25, -5.75, 3.0]`", "`[-50.0, 13.5, 3.0, 2.5, 6.0, -32.0]`"])


@page(S + "rational-functions/")
def rationals(a):
    xs = [F(k, 4) for k in range(-40, 41)]
    W = lambda lam: 60 / (10 - lam)  # noqa: E731
    a("problem", [round(W(x), 6) for x in (5, 8, 9, 9.5, 9.9)] == [12, 30, 60, 120, 600] and (30 - 12) / 3 == 6 and 30 + 1.5 * 6 == 39, says=["so 39 minutes", "which is ten hours"])
    a("step1", all(F(1) / x * x == 1 for x in (F(1, 100), F(1, 10), 1, 10, 100)))
    f2 = lambda x: (x + 1) / (x - 2)  # noqa: E731
    a(
        "step2",
        [round(f2(x)) for x in (1.9, 1.99, 1.999, 2.001, 2.01, 2.1)] == [-29, -299, -2999, 3001, 301, 31] and [round(3 / (x - 2)) for x in (1.9, 1.99, 1.999, 2.001, 2.01, 2.1)] == [-30, -300, -3000, 3000, 300, 30]
        and all(f2(x) - 3 / (x - 2) == 1 for x in xs if x != 2),
    )
    a("step3", (f2(F(-2)), f2(F(0)), f2(F(3))) == (F(1, 4), F(-1, 2), 4) and all((f2(x) > 0) == (x < -1 or x > 2) for x in xs if x != 2) and not all((f2(x) > 0) == (x > -1) for x in xs if x != 2))
    a("step4", rounds_to(5 * 100 / (100**2 + 1), "0.049995") and rounds_to((2 * 100**2 - 1) / (100**2 + 1), "1.9997") and rounds_to(100**3 / (100**2 + 1), "99.99") and 5 * 0 / 1 == 0)
    a("step5", all((x * x - 4) / (x - 2) == x + 2 for x in xs if x != 2) and 2 * 2 - 3 == 1 and all((x - 2) / (x - 2) ** 2 == 1 / (x - 2) for x in xs if x != 2))
    f6 = lambda x: (2 * x + 1) / (x - 3)  # noqa: E731
    a("step6", all(f6(x) == 2 + 7 / (x - 3) for x in xs if x != 3) and (F(7, 10 - 3), F(7, 73 - 3), F(7, 703 - 3)) == (1, F(1, 10), F(1, 100)))
    a("step7", all(F(p, 100) / (1 - F(p, 100)) == m for p, m in ((50, 1), (75, 3), (90, 9), (95, 19), (99, 99))) and all(F(m) / (m + 1) == F(p, 100) for p, m in ((50, 1), (90, 9), (99, 99))) and 99 - 9 == 90)
    a("why", rounds_to((3 * 1000**2 + 5) / (2 * 1000**2 - 1000), "1.50075"))
    f = lambda x: (x * x - 4) / (x * x - 2 * x - 3)  # noqa: E731
    ok = [x for x in xs if x not in (-1, 3)]
    a(
        "E1",
        all(f(x) == (x - 2) * (x + 2) / ((x - 3) * (x + 1)) for x in ok) and f(F(0)) == F(4, 3) and f(F(-3)) == F(5, 12) and rounds_to(float(f(F(-3, 2))), "-0.78") and rounds_to(float(f(F(5, 2))), "-1.29") and f(F(4)) == F(12, 5)
        and all((f(x) > 0) == (x < -2 or -1 < x < 2 or x > 3) for x in ok) and f(F(1, 2)) == 1 and [x for x in ok if f(x) == 1] == [F(1, 2)] and f(F(10)) == F(96, 77) and f(F(-10)) == F(96, 117)
        and rounds_to(96 / 77, "1.25") and rounds_to(96 / 117, "0.82"),
        says=["It crosses its horizontal asymptote at $$x = 0.5$$"],
    )
    c = lambda x: (2 + F(8, 10) * x) / (10 + x)  # noqa: E731
    a(
        "E2",
        c(0) == F(1, 5) and c(10) == F(1, 2) and c(50) == F(7, 10) and all(c(x) == F(8, 10) - F(6, 10 + x) for x in range(0, 700, 7)) and c(590) == F(79, 100) and all(F(1, 5) <= c(x) < F(8, 10) for x in range(0, 5000, 13))
        and 2 + F(8, 10) * F(-5, 2) == 0,
        says=["Ten litres of concentrate give 50% and fifty litres give 70%", "which is $$x = 590$$ litres"],
    )
    A = lambda t: (F(49, 10) * t * t - F(196, 10)) / (t - 2)  # noqa: E731
    a(
        "E3",
        all(A(F(t)) == F(49, 10) * (F(t) + 2) for t in ("3", "2.5", "2.1", "2.01", "1.99", "1.9")) and [float(A(F(t))) for t in ("3", "2.5", "2.1", "2.01", "1.99", "1.9")] == [24.5, 22.05, 20.09, 19.649, 19.551, 19.11]
        and F(49, 10) * (F("2.01") ** 2 - F("1.99") ** 2) == F("0.392") and F(98, 10) * 2 == F(196, 10),
        says=["settle on 19.6 m/s"],
    )
    a(1, (-2 + 2) == 0 and F(1, -2 - 2) == F(-1, 4) and rounds_to(-0.01 / (2.01**2 - 4), "-0.249") and round(0.01 / 0.01**2) == 100 and all(x * x - 5 * x + 6 == (x - 2) * (x - 3) and x * x - 2 * x + 1 == (x - 1) ** 2 for x in xs), says="(c) $$x \\neq \\pm 2$$, asymptote $$x = 2$$, hole $$\\left(-2, -\\frac{1}{4}\\right)$$")
    g2 = lambda x: (7 - 2 * x**3) / (x**3 + 100 * x * x)  # noqa: E731
    a(
        2,
        rounds_to(3999 / 2007, "1.993") and rounds_to(1005 / 999999, "0.001") and rounds_to((3e6 - 1000) / (5 - 1e6), "-2.999") and rounds_to((1e9 + 1) / (1e6 + 1), "999.999") and rounds_to(1999 * 1003 / (1001 * 3995), "0.501")
        and 7 - 2 * 1000**3 == -1999999993 and 1000**3 + 100 * 1000**2 == 1100000000 and rounds_to(g2(1000), "-1.818") and rounds_to(g2(100000), "-1.998") and rounds_to(g2(100), "-1.0"),
        says="(f) towards −2, but at 1,000 it is only at −1.818",
    )
    a(
        3,
        all((3 * x + 5) / (x + 1) == 3 + 2 / (x + 1) and x / (x + 1) == 1 - 1 / (x + 1) for x in xs if x != -1) and all((3 - 4 * x) / (x + 2) == -4 + 11 / (x + 2) for x in xs if x != -2)
        and all((2 * x - 2) / (2 * x + 1) == 1 - F(3, 2) / (x + F(1, 2)) for x in xs if x != F(-1, 2)),
        says="(c) $$-4 + \\frac{11}{x + 2}$$",
    )
    f4 = lambda x: 2 * x / (x * x - 1)  # noqa: E731
    ok4 = [x for x in xs if x not in (-1, 1)]
    a(4, (f4(F(-2)), f4(F(-1, 2)), f4(F(1, 2)), f4(F(2))) == (F(-4, 3), F(4, 3), F(-4, 3), F(4, 3)) and all(f4(-x) == -f4(x) for x in ok4) and all((f4(x) > 0) == (-1 < x < 0 or x > 1) for x in ok4) and [x for x in ok4 if f4(x) == 0] == [0], says="crosses its horizontal asymptote at the origin")
    f5 = lambda x: 2 - 4 / (x + 1)  # noqa: E731
    a(5, f5(F(1)) == 0 and f5(F(0)) == -2 and all(f5(x) == (2 * x - 2) / (x + 1) for x in xs if x != -1), says="$$f(x) = 2 - \\dfrac{4}{x + 1} = \\dfrac{2x - 2}{x + 1}$$")
    g = lambda x: (x * x + x - 6) / (x - 2)  # noqa: E731
    h = lambda x: (x * x + x - 5) / (x - 2)  # noqa: E731
    pts = [F(s) for s in ("1.9", "1.99", "2.01", "2.1")]
    a(6, [float(g(x)) for x in pts] == [4.9, 4.99, 5.01, 5.1] and [float(h(x)) for x in pts] == [-5.1, -95.01, 105.01, 15.1] and all(g(x) == x + 3 and h(x) == g(x) + 1 / (x - 2) for x in xs if x != 2), says="g has a hole at $$(2, 5)$$")
    w = lambda x: 80 * x / (x + 6)  # noqa: E731
    a(7, w(6) == 40 and rounds_to(w(12), "53.3") and w(54) == 72 and 72 == 0.9 * 80 and w(24) == 64 and rounds_to(80 / 6, "13.3") and rounds_to(w(0.5), "6.2") and rounds_to(13.3 * 0.5, "6.7") and round(2 * w(12)) == 107, says="The model says 64")
    P = lambda i, top=24, half=200: top * i / (i + half)  # noqa: E731
    a(
        8,
        P(100) == 8 and P(600) == 18 and rounds_to(P(2000), "21.8") and rounds_to(P(1200), "20.6") and round(100 * (P(1200) / 18 - 1)) == 14 and P(100, 16, 100) == 8 and P(200) == 12 and round(100 * P(2000) / 24) == 91
        and 6 * 4800 == 28800 and 6 * 8 == 48,
        says="(a) $$a = 24$$ and $$b = 200$$",
    )
    v = lambda u: 50 * u / (u - 50)  # noqa: E731
    a(
        9,
        all(close(v(u), 50 + 2500 / (u - 50)) and close(1 / u + 1 / v(u), 1 / 50) for u in (60, 100, 150, 450, 1000, 5000, 25)) and (v(100), v(150), v(55), v(51), v(450), v(25)) == (100, 75, 550, 2550, 56.25, -50)
        and rounds_to(v(1000), "52.6") and rounds_to(v(5000), "50.5") and 2500 / 6.25 == 400 and F(1, 450) + F(8, 450) == F(1, 50) and 1 / F("56.25") == F(8, 450),
        says="(d) 450 mm",
    )
    f10 = lambda x: (x * x - 9) / (x * x - 2 * x - 3)  # noqa: E731
    ok10 = [x for x in xs if x not in (-1, 3)]
    a(10, all(f10(x) == (x + 3) / (x + 1) for x in ok10) and F(6, 4) == F(3, 2) and f10(F(0)) == 3 and not [x for x in ok10 if f10(x) == 1] and [x for x in ok10 if f10(x) == 0] == [-3] and rounds_to(6.01 / 4.01, "1.499"), says="4 right, but the reason is false")
    k = lambda x: (x * x + 1) / x  # noqa: E731
    a(11, all(k(x) == x + 1 / x and k(x) - 2 == (x - 1) ** 2 / x and k(x) >= 2 for x in xs if x > 0) and (k(F(1, 2)), k(F(1)), k(F(2)), k(F(10))) == (F(5, 2), 2, F(5, 2), F(101, 10)), says="The square, with a perimeter of 4 m")
    cases = [(2, 1, 1, -3), (3, 5, 1, 1), (2, -2, 2, 1), (-4, 3, 1, 2), (5, 7, -3, 4)]
    a(
        12,
        all((p * x + q) / (r * x + s) == F(p, r) + F(q * r - p * s, r * r) / (x + F(s, r)) for p, q, r, s in cases for x in xs if r * x + s != 0)
        and all((-s * ((p * x + q) / (r * x + s)) + q) / (r * ((p * x + q) / (r * x + s)) - p) == x for p, q, r, s in cases for x in xs if r * x + s != 0)
        and F(2 * 4 + 1, 4 - 3) == 9 and F(3 * 9 + 1, 9 - 2) == 4 and all((2 * x + 4) / (x + 2) == 2 for x in xs if x != -2),
        says="with the two asymptotes exchanged",
    )
    a(
        13,
        rounds_to(60 / (10 - 9.5 * 0.95), "61.5") and close(60 / (10.5 - 9.5), 60) and 2 * 10 - 9.5 == 10.5 and 2 * 10 - 5 == 15 and [round(1 / (1 - r)) for r in (0.5, 0.8, 0.9, 0.95, 0.99)] == [2, 5, 10, 20, 100]
        and [round(6 / (1 - r)) for r in (0.5, 0.8, 0.9, 0.95, 0.99)] == [12, 30, 60, 120, 600] and rounds_to(1 / (1 - 0.88), "8.3") and 0.99 * 1.1 > 1,
        says="(b) $$\\mu' = 2\\mu - \\lambda$$",
    )
    m = lambda s: 1.2 * s / (4 + s)  # noqa: E731
    a("paper", [round(m(s), 3) for s in (0.4, 1, 4, 20, 100, 400)] == [0.109, 0.24, 0.6, 1.0, 1.154, 1.188] and round(100 * (m(400) / m(100) - 1)) == 3 and close(0.3 * 0.4, 0.12), says=["against the exact 0.109"])
    spd = lambda t: (4.9 * t * t - 19.6) / (t - 2)  # noqa: E731
    a("code", [round(spd(2 + 10.0**-j), 6) for j in (1, 3, 5, 7, 9)] == [20.09, 19.6049, 19.600049, 19.600001, 19.6], says=["15 16.0", "hole at the height 19.6"])


def tax38(x):
    if x <= 12000:
        return F(0)
    if x <= 50000:
        return F(2, 10) * (x - 12000)
    return 7600 + F(4, 10) * (x - 50000)


@page(S + "functions-in-pieces/")
def pieces(a):
    fl, ce = math.floor, math.ceil
    T = tax38
    grid = range(0, 90001, 250)
    a("problem", T(49000) == 7400 and T(52000) == 8400 and F(2, 10) * 49000 == 9800 and F(4, 10) * 52000 == 20800 and 20800 - 9800 == 11000 and 3000 - (8400 - 7400) == 2000, says=["The rise of 3,000 costs 1,000 in tax and leaves 2,000"])
    a("step1", (T(9000), T(30000), T(80000)) == (0, 3600, 19600) and F(2, 10) * 38000 == 7600)
    a("step2", T(12000) == 0 and T(50000) == 7600 and 7600 + F(4, 10) * 0 == 7600 and round(100 * 8400 / 52000) == 16 and all(0 <= T(x + 1) - T(x) <= F(4, 10) for x in range(0, 90000, 137)))
    a("step4", all(T(x) == F(2, 10) * max(0, x - 12000) + F(2, 10) * max(0, x - 50000) for x in grid) and all(abs(2 * x - 6) == (2 * x - 6 if x >= 3 else 6 - 2 * x) for x in [F(k, 4) for k in range(-40, 41)]))
    a("step5", [fl(x) for x in (2.7, 2, 0.4, -0.4, -2, -2.7)] == [2, 2, 0, -1, -2, -3] and [ce(x) for x in (2.7, 2, 0.4, -0.4, -2, -2.7)] == [3, 2, 1, 0, -2, -2] and int(-2.7) == -2 and ce(130 / 48) == 3 and fl(130 / 48) == 2 and rounds_to(130 / 48, "2.71") and fl(2.4 + 0.5) == 2 and fl(2.5 + 0.5) == 3 and all(2 * ce(t) == (2 if t <= 1 else 4) for t in (0.2, 1, 1.01, 2)))
    a("step6", 17 == 3 * 5 + 2 and (22 + 9) % 24 == 7 and fl(-7 / 3) == -3 and -7 % 3 == 2 and -7 - 3 * int(-7 / 3) == -1 and (31 - 7) % 24 == 0)
    a("step7", 100 // 7 == 14 and fl(7.2) - ce(2.5) + 1 == 5 and all(n == n // 2 + ce(n / 2) for n in range(-50, 51)) and all(ce(n / k) == (n + k - 1) // k for n in range(0, 400) for k in range(1, 30)) and (130 + 47) // 48 == 3 and rounds_to(177 / 48, "3.69"))
    N = lambda x: x - T(x)  # noqa: E731
    a(
        "E1",
        all(N(x) == (x if x <= 12000 else F(8, 10) * x + 2400 if x <= 50000 else F(6, 10) * x + 12400) for x in grid) and N(12000) == 12000 and N(50000) == 42400 and (N(9000), N(47000), N(60000)) == (9000, 40000, 48400)
        and T(47000) == 7000 and T(60000) == 11600 and (48400 - 2400) / F(8, 10) == 57500 and N(57500) == 46900 and all(N(x + 250) > N(x) for x in grid),
        says=["The three people earned 9,000, 47,000 and 60,000"],
    )
    A = lambda g: 10 if g <= 5 else 10 + 3 * ce(g - 5)  # noqa: E731
    use = [F("4.2"), F("6.5"), F("8.3"), F("9.6"), F("5.0"), F("10.4")]
    gs = [F(k, 20) for k in range(0, 260)]
    a(
        "E2",
        [A(F(g)) for g in ("4.2", "5", "5.1", "8", "9.3", "8.5")] == [10, 10, 13, 19, 25, 22] and all((A(g) < 22) == (g <= 8) and (A(g) == 22) == (8 < g <= 9) for g in gs) and [A(g) for g in use] == [10, 16, 22, 25, 10, 28]
        and sum(A(g) for g in use) == 111 and 6 * 22 == 132 and rounds_to(float(sum(use) / 6), "7.33") and 6 * A(sum(use) / 6) == 114,
        says=["Over the six months plan A would have cost 111 against 132"],
    )
    a("E3", (3 - 5) % 24 == 22 and fl(-2 / 24) == -1 and int(-2 / 24) == 0 and -2 - 24 * int(-2 / 24) == -2 and (-2 + 24) % 24 == 22 and (22 + 24) % 24 == 22 and (3 + 9) % 24 == 12 and (7 - 5) % 24 == 2, says=["gives 22 in both languages"])
    f1 = lambda x: x * x if x < 1 else (3 - x if x < 4 else 2)  # noqa: E731
    xs = [F(k, 8) for k in range(-80, 120)]
    a(1, [f1(F(x)) for x in ("-2", "0.5", "1", "3.9", "4", "10")] == [4, F(1, 4), 2, F(-9, 10), 2, 2] and [x for x in xs if f1(x) == 1] == [-1, 2] and min(f1(x) for x in xs) > -1 and f1(F(399, 100)) < F(-98, 100), says="(c) $$x = -1$$ and $$x = 2$$. (d) $$(-1, \\infty)$$")
    a(
        2,
        all(abs(2 * x + 4) == (2 * x + 4 if x >= -2 else -2 * x - 4) and x + abs(x) == (2 * x if x >= 0 else 0) == 2 * max(0, x) and abs(x - 1) - abs(x + 1) == (2 if x < -1 else -2 * x if x <= 1 else -2) and max(x, 2 - x) == (x if x >= 1 else 2 - x) for x in xs),
        says="(c) 2 for $$x < -1$$, $$-2x$$ for $$-1 \\le x \\le 1$$, −2 for $$x > 1$$",
    )
    v3 = (3.99, 3.01, -0.5, -4, 3.5, -3.5)
    a(3, [fl(x) for x in v3] == [3, 3, -1, -4, 3, -4] and [ce(x) for x in v3] == [4, 4, 0, -4, 4, -3] and [fl(x + 0.5) for x in (2.5, 2.49, -2.5)] == [3, 2, -2] and all(ce(x) - fl(x) == (0 if x == int(x) else 1) for x in xs), says="(b) 3, 2 and −2")
    a(4, (47 % 5, 100 % 7, -1 % 7, -15 % 4, 109 % 24, 102 % 7, -98 % 7) == (2, 2, 6, 1, 13, 4, 0) and 109 == 4 * 24 + 13 and 100 == 14 * 7 + 2 and fl(-15 / 4) == -4, says="(e) 13 o'clock. (f) A Friday, and a Monday")
    c5 = lambda m: m // 2 if m % 2 == 0 else 3 * m + 1  # noqa: E731
    a(5, 2 + 1 != 2 * 2 and 2 + 2 == 2 * 2 and [c5(6), c5(3), c5(10), c5(5), c5(16), c5(8), c5(4), c5(2)] == [3, 10, 5, 16, 8, 4, 2, 1], says="(b) and (d) are functions on the sets given")
    f6 = lambda x: x + 4 if x < 0 else (2 if x <= 2 else 4 - x)  # noqa: E731
    d6 = [F(k, 8) for k in range(-24, 41)]
    a(6, (f6(-3), f6(0), f6(2), f6(5)) == (1, 2, 2, -1) and min(f6(x) for x in d6) == -1 and max(f6(x) for x in d6) < 4 and f6(F(-1, 8)) == F(31, 8), says="the domain $$[-3, 5]$$ and the range $$[-1, 4)$$")
    P = lambda h: 18 * h if h <= 40 else 720 + 27 * (h - 40)  # noqa: E731
    a(
        7,
        all(P(h) == 18 * h + 9 * max(0, h - 40) for h in [F(k, 4) for k in range(0, 300)]) and (P(35), P(40), P(46), P(49), P(30)) == (630, 720, 882, 963, 540) and all(P(h) == 27 * h - 360 for h in range(41, 90))
        and rounds_to(882 / 46, "19.17") and P(60) / 60 == 21 and 18 * 46 + 9 * 6 == 882,
        says="(d) 49 hours and 30 hours",
    )
    a(
        8,
        ce(1234 / 25) == 50 and 49 * 25 == 1225 and 1234 % 25 == 9 and (1000 // 25, 1000 % 25, 1233 // 25, 1233 % 25) == (40, 0, 49, 8) and 1234 // 25 + 1 == 50 and 1250 // 25 + 1 == 51 and ce(1250 / 25) == 50 and 0 // 25 + 1 == 1
        and ((1250 + 24) // 25, (1234 + 24) // 25, 24 // 25) == (50, 50, 0) and rounds_to(1274 / 25, "50.96") and rounds_to(1258 / 25, "50.32") and [m for m in range(1, 200) if m // 25 + 1 != ce(m / 25)] == [25, 50, 75, 100, 125, 150, 175],
        says="(c) It is wrong for 1,250 and for every other multiple of 25",
    )
    R = lambda x: x + 2400 if x <= 30000 else x  # noqa: E731
    R2 = lambda x: x + max(0, 2400 - F(4, 10) * (x - 30000)) if x >= 30000 else x + 2400  # noqa: E731
    es = range(20000, 45001, 100)
    a(
        9,
        R(30000) == 32400 and R(31500) == 31500 and 32400 - 31500 == 900 and all((R(x) < R(30000)) == (x < 32400) for x in es if x > 30000) and R2(36000) == 36000 and R2(30000) == 32400
        and all(R2(x) == (x + 2400 if x <= 30000 else F(6, 10) * x + 14400 if x <= 36000 else x) for x in es) and all(R2(x + 100) > R2(x) for x in es) and R2(31500) == 33300 and F(6, 10) * 1500 == 900,
        says="(c) For earnings above 30,000 and below 32,400",
    )
    bucket = lambda t: 300 * fl(t / 300)  # noqa: E731
    wrong = lambda t: 300 * int(t / 300)  # noqa: E731
    a(10, [bucket(t) for t in (1000, 299, 300, -100, -300, -301)] == [900, 0, 300, -300, -300, -600] and [t for t in range(-700, 700) if wrong(t) == 0] == list(range(-299, 300)) and len(range(-299, 300)) == 599 and [t for t in range(-700, 700) if bucket(t) == 0] == list(range(0, 300)) and [t for t in range(-700, 700) if bucket(t) == -300] == list(range(-300, 0)), says="(c) The 599 seconds from −299 to 299")
    reals = [k / 16 for k in range(-80, 81)]
    a(
        11,
        all(ce(x) == -fl(-x) for x in reals) and all(fl(x + m) == fl(x) + m for x in reals for m in range(-5, 6)) and fl(0.5 + 0.5) == 1 and fl(0.5) + fl(0.5) == 0 and fl(2 * 0.5) == 1 and 2 * fl(0.5) == 0
        and all(fl(x) + fl(y) <= fl(x + y) <= fl(x) + fl(y) + 1 for x in reals for y in reals[::7]) and fl(2.3) == 2 and fl(-2.7) + 5 == 2,
        says="(a) and (b) are true. (c) and (d) are false",
    )
    halvings, m = 0, 1000
    seq = [m]
    while m > 1:
        m //= 2
        seq.append(m)
        halvings += 1
    both = [k for k in range(1, 101) if k % 7 == 0 or k % 11 == 0]
    a(
        12,
        1000 // 7 == 142 and 1000 // 11 == 90 and 1000 // 77 == 12 and len([k for k in range(1, 1001) if k % 7 == 0 or k % 11 == 0]) == 220 and len([k for k in range(-5, 100) if 13.2 <= k <= 57.9]) == 44 == fl(57.9) - ce(13.2) + 1
        and seq == [1000, 500, 250, 125, 62, 31, 15, 7, 3, 1] and halvings == 9 and both == [7, 11, 14, 21, 22, 28, 33, 35, 42, 44, 49, 55, 56, 63, 66, 70, 77, 84, 88, 91, 98, 99] and len(both) == 22 and 2**9 == 512 and 2**10 == 1024,
        says="(a) 142. (b) 220. (c) 44.",
    )
    frac = lambda x: x - fl(x)  # noqa: E731
    a(
        13,
        [round(float(frac(F(x))), 2) for x in ("2.7", "5", "-2.7", "-0.25")] == [0.7, 0, 0.3, 0.75] and all((fl(x / 3) == 4) == (12 <= x < 15) and (ce(2 * x) == 7) == (3 < x <= F(7, 2)) for x in [F(k, 16) for k in range(0, 320)])
        and all((fl(x) == 4 and fl(x + F(1, 2)) == 5) == (F(9, 2) <= x < 5) for x in [F(k, 16) for k in range(0, 160)]) and all(0 <= frac(x) < 1 and frac(x + 1) == frac(x) for x in xs),
        says="(c) $$12 \\le x < 15$$, and $$3 < x \\le 3.5$$",
    )
    a("paper", [(k - 1) // 3 for k in range(1, 11)] == [0, 0, 0, 1, 1, 1, 2, 2, 2, 3] and all((3 * f < k) == (f <= (k - 1) // 3) for k in range(1, 60) for f in range(0, 30)) and 4 - 2 * 1 > 1 and not 3 - 2 * 1 > 1 and 3 // 3 == 1, says=["provided at most"])
    a("code", divmod(-7, 3) == (-3, 2) and int(-7 / 3) == -2, says=["-7 (-3, 2) (-2, -1) (-3, 2)", "[9000, 40000, 48400]"])


def _diffs(v):
    return [b - a for a, b in zip(v, v[1:])]


def _ratios(v):
    return [F(b) / F(a) for a, b in zip(v, v[1:])]


BOYLE6 = [(48, 29 + F(2, 16), 29 + F(2, 16)), (40, 35 + F(5, 16), F(35)), (32, 44 + F(3, 16), 43 + F(11, 16)), (24, 58 + F(13, 16), 58 + F(2, 8)), (16, 87 + F(14, 16), 87 + F(3, 8)), (12, 117 + F(9, 16), 116 + F(4, 8))]


@page(S + "choosing-a-function/")
def choosing(a):
    d, r = _diffs, _ratios
    a("problem", F(600, 20**2) == F(1350, 30**2) == F(2400, 40**2) == F(15, 10) and F("13.5") - 6 == F("7.5") and F("13.5") + F("7.5") == 21 and F(15, 1000) * 40**2 == 24, says=["The three quotients are equal"])
    a("step3", d([7, 10, 13, 16, 19]) == [3, 3, 3, 3] and [3 * x + 7 for x in range(5)] == [7, 10, 13, 16, 19])
    q = [2 * x * x - x + 3 for x in range(5)]
    a("step4", q == [3, 4, 9, 18, 31] and d(q) == [1, 5, 9, 13] and d(d(q)) == [4, 4, 4] and [y - 2 * x * x for x, y in enumerate(q)] == [3, 2, 1, 0, -1] == [3 - x for x in range(5)])
    a("step5", [2 * 3**x for x in range(5)] == [2, 6, 18, 54, 162] and r([2, 6, 18, 54, 162]) == [3, 3, 3, 3])
    a("step6", [3 * x * x for x in (1, 2, 4, 8)] == [3, 12, 48, 192] and r([3, 12, 48, 192]) == [4, 4, 4] and rounds_to(2**0.5, "1.41") and rounds_to(2**1.5, "2.83") and 2**-2 == F(1, 4))
    tur = [32, 108, 256, 500, 864]
    P = lambda v: 0 if v < 3 else F(1, 2) * v**3 if v <= 12 else 864 if v <= 25 else 0  # noqa: E731
    a(
        "E1",
        d(tur) == [76, 148, 244, 364] and d(d(tur)) == [72, 96, 120] and d(d(d(tur))) == [24, 24] and F(256, 32) == 8 == F(864, 108) and [P(v) for v in (4, 6, 8, 10, 12)] == tur and F(108 - 32, 2) == 38 and 32 + 38 * 8 == 336
        and 864 / 336 > 2.5 and round(0.5 * 11**3) == 666 and 0.5 * 25**3 == 7812.5 and P(2) == 0 and P(20) == 864 and P(26) == 0,
        says=["The readings follow $$P = 0.5\\,v^3$$ exactly"],
    )
    cab = [1, 3, 6, 10, 15]
    C = lambda n: F(n * (n - 1), 2)  # noqa: E731
    a(
        "E2",
        d(cab) == [2, 3, 4, 5] and d(d(cab)) == [1, 1, 1] and [C(n) for n in range(2, 7)] == cab and [c - F(n * n, 2) for n, c in zip(range(2, 7), cab)] == [-F(n, 2) for n in range(2, 7)] and C(100) == 4950 and C(200) == 19900
        and rounds_to(19900 / 4950, "4.02") and C(1) == 0 and [round(float(x), 2) for x in r(cab)] == [3, 2, 1.67, 1.5],
        says=["A hundred computers need 4,950 cables against 100"],
    )
    U = lambda t: 100 * 2 ** (t - 1)  # noqa: E731
    Q = lambda t: 50 * t * t - 50 * t + 100  # noqa: E731
    a(
        "E3",
        [U(t) for t in (1, 2, 3)] == [100, 200, 400] == [Q(t) for t in (1, 2, 3)] and U(12) == 204800 and Q(12) == 6700 and 30 < U(12) / Q(12) < 31 and (U(4), Q(4)) == (800, 700) and [100 - 50 * t for t in (1, 2, 3)] == [50, 0, -50]
        and Q(12) + 11 * 10 * 9 == 7690,
        says=["cannot be decided from three counts"],
    )
    a(
        1,
        d([4, 9, 14, 19, 24]) == [5] * 4 and r([80, 40, 20, 10, 5]) == [F(1, 2)] * 4 and d([x**3 for x in range(5)]) == [1, 7, 19, 37] and d(d(d([x**3 for x in range(5)]))) == [6, 6]
        and [x * y for x, y in zip((1, 2, 3, 4, 6), (60, 30, 20, 15, 10))] == [60] * 5 and [2 * x * x - x + 5 for x in range(5)] == [5, 6, 11, 20, 33] and d(d([5, 6, 11, 20, 33])) == [4, 4, 4]
        and [F(3, 2) * x * x + 1 for x in (0, 2, 4, 6)] == [1, 7, 25, 55] and d(d([1, 7, 25, 55])) == [12, 12] and 8 * F(3, 2) == 12,
        says="(e) the quadratic $$2x^2 - x + 5$$. (f) the quadratic $$1.5x^2 + 1$$",
    )
    a(2, 1 - F(15, 100) == F(85, 100) and 2**3 == 8, says="(e) saturation. (f) in pieces. (g) exponential decay")
    a(
        3,
        [2 * x**3 for x in (1, 3, 9)] == [2, 54, 1458] and [5 * math.isqrt(x) for x in (1, 4, 9, 16)] == [5, 10, 15, 20] and [F(48, x * x) for x in (2, 4, 8)] == [12, 3, F(3, 4)] and 27 == 3**3 and close(4**0.5, 2),
        says="(a) $$y = 2x^3$$. (b) $$y = 5\\sqrt{x}$$",
    )
    a(
        4,
        r([500, 600, 720, 864]) == [F(6, 5)] * 3 and round(500 * 1.2**6) == 1493 and rounds_to(1.2**6, "2.986") and r([F(80), F("51.2"), F("32.768")]) == [F(64, 100)] * 2 and F(8, 10) ** 2 == F(64, 100)
        and 80 * F(8, 10) == 64 and 80 * F(8, 10) ** 3 == F("40.96") and 80 * F(8, 10) ** 4 == F("32.768"),
        says="with 64 after 1 hour and 40.96 after 3 hours",
    )
    a(
        5,
        13 - 3 * 2 == 7 and F(-8, 10) * 5 * (5 - 10) == 20 and F(100 * 30, 60) == 50 and 500 * F(9, 10) == 450 and 5 * 2**3 == 40 and min(20, 4 * math.ceil(2.5)) == 12 and min(20, 4 * math.ceil(7)) == 20,
        says="(a) $$13 - 3x$$. (b) $$-0.8\\,x\\,(x - 10)$$",
    )
    a(6, F(6 - 3, 2 - 1) == F(12 - 6, 4 - 2) == 3 and F(3, 2) * 2**1 == 3 and F(3, 2) * 2**2 == 6 and F(3, 2) * 2**4 == 24, says="The exponential does not fit")
    boil = [F("100.0"), F("96.7"), F("93.4"), F("90.0"), F("86.8")]
    B = lambda h: 100 - F(33, 10000) * h  # noqa: E731
    a(
        7,
        d(boil) == [F("-3.3"), F("-3.3"), F("-3.4"), F("-3.2")] and (boil[4] - boil[0]) / 4000 == F(-33, 10000) and [boil[k] - B(1000 * k) for k in (1, 2, 3)] == [0, 0, F(-1, 10)] and B(2500) == F("91.75")
        and rounds_to(float(B(8849)), "70.8") and rounds_to(0.0033 * 8849, "29.2"),
        says="with the residuals 0, 0 and −0.1 °C",
    )
    a(
        8,
        [F(400, x * x) for x in (1, 2, 4, 5)] == [400, 100, 25, 16] and round(400 / 9) == 44 and F(400, 10**2) == 4 and F(400, 4**2) == 25 and F(400, 2**2) == 100,
        says="(b) About 44 lux. (c) At 10 m",
    )
    Y = lambda x: F(6 * x, x + 40)  # noqa: E731
    a(
        9,
        (Y(20), Y(60), Y(160)) == (2, F(36, 10), F(48, 10)) and F(16, 10) / 40 == F(4, 100) and F(12, 10) / 100 == F(12, 1000) and F(96) / F(24, 10) == 40 and rounds_to(float(Y(320)), "5.33")
        and round(float((Y(320) - Y(160)) * 200)) == 107 and (Y(60) - Y(20)) * 200 == 320 and Y(40) == 3,
        says="From 160 to 320 kg it does not, about 107 for 160",
    )
    xs10, ys10 = [1, 2, 4, 7, 11], [5, 8, 14, 23, 35]
    a(10, d(ys10) == [3, 6, 9, 12] and d(xs10) == [1, 2, 3, 4] and [3 * x + 2 for x in xs10] == ys10, says="the function is the line $$y = 3x + 2$$")
    ok11 = True
    for (ca, cb, cc, h) in [(2, -1, 5, 1), (F(3, 2), 0, 1, 2), (-3, 7, 2, F(1, 2))]:
        vals = [ca * (k * h) ** 2 + cb * k * h + cc for k in range(6)]
        ok11 = ok11 and d(d(vals)) == [2 * ca * h * h] * 4
        cub = [ca * (k * h) ** 3 + cb * (k * h) ** 2 + cc for k in range(6)]
        ok11 = ok11 and d(d(d(cub))) == [6 * ca * h**3] * 3
    a(11, ok11, says="so the third differences are $$6a\\,h^3$$")
    a(
        12,
        40 * 3 == 120 and 20 * 2**3 == 160 and [10 * x * x + 10 * x + 20 for x in (1, 2, 3)] == [40, 80, 140] and [40 * x + 100 * (x - 1) * (x - 2) for x in (1, 2, 3)] == [40, 80, 320] and [20 * 2**x for x in (1, 2)] == [40, 80],
        says="It cannot be decided from two counts",
    )
    ice = [(2, F("4.2")), (4, F("6.0")), (6, F("7.3")), (8, F("8.5"))]
    m13 = (ice[3][1] - ice[0][1]) / 6
    a(
        13,
        rounds_to(float(m13), "0.717") and rounds_to(float(ice[1][1] - (ice[0][1] + 2 * m13)), "0.37") and rounds_to(float(ice[2][1] - (ice[0][1] + 4 * m13)), "0.23") and [round(float(y * y / t), 2) for t, y in ice] == [8.82, 9.0, 8.88, 9.03]
        and [round(float(y) - 3 * t**0.5, 2) + 0 for t, y in ice] == [-0.04, 0.0, -0.05, 0.01] and 3 * 25**0.5 == 15 and round(float(2 + (15 - ice[0][1]) / m13)) == 17 and rounds_to(float((15 - ice[0][1]) / m13), "15.07")
        and rounds_to(6.0 / 4.2, "1.43") and rounds_to(8.5 / 6.0, "1.42") and d([y for _, y in ice]) == [F("1.8"), F("1.3"), F("1.2")],
        says="(d) Day 25 by the root, day 17 by the line",
    )
    prod = [sp * dd for sp, dd, _ in BOYLE6]
    a(
        "paper",
        prod == [1398, F("1412.5"), 1414, F("1411.5"), 1406, F("1410.75")] and [round(float(dd - e), 2) for _, dd, e in BOYLE6] == [0, 0.31, 0.5, 0.56, 0.5, 1.06] and all(float(dd - e) / float(dd) < 0.012 for _, dd, e in BOYLE6)
        and F(1398, 32) == 43 + F(11, 16) and F(1398, 12) == F(233, 2) and F(1398, 40) == F("34.95") and rounds_to(float(BOYLE6[3][1] / BOYLE6[0][1]), "2.02") and rounds_to(float(BOYLE6[5][1] / BOYLE6[3][1]), "2.00")
        and [round(float(dd) - 1408.09 / sp, 2) for sp, dd, _ in BOYLE6] == [-0.21, 0.11, 0.18, 0.14, -0.13, 0.22] and all(abs(e - F(1398, sp)) <= F(1, 16) for sp, _, e in BOYLE6),
        says=["1,398, 1,412.5, 1,414, 1,411.5, 1,406 and 1,410.75", "0, 0.31, 0.50, 0.56, 0.50 and 1.06", "−0.21, 0.11, 0.18, 0.14, −0.13 and 0.22"],
    )
    a("code", rounds_to(float(sum(prod) / 6), "1408.8"), says=["[76, 148, 244, 364] [72, 96, 120]", "1408.8 [-0.22, 0.09, 0.16, 0.11, -0.17, 0.16]"])


@page(S + "mixed-practice/")
def mixed3(a):
    fl, ce = math.floor, math.ceil
    d, r = _diffs, _ratios
    rate = lambda n: F(30 + n, 100 + n)  # noqa: E731
    a(1, rate(40) == F(1, 2) and rate(600) == F(9, 10) and rate(0) == F(3, 10) and all(rate(n) < 1 for n in range(0, 5000, 7)) and F(30, 100 + 10**6) < F(1, 10**4), says="(b) 40 throws for 50%, and 600 throws for 90%")
    f2 = lambda x: x * x - 3 * x  # noqa: E731
    xs = [F(k, 4) for k in range(-20, 21)]
    a(
        2,
        f2(-2) == 10 and all(f2(t + 1) == t * t - t - 2 for t in xs) and all(f2(2 * x) == 4 * x * x - 6 * x and ((f2(2 * x) == 2 * f2(x)) == (x == 0)) for x in xs)
        and all((f2(x + h) - f2(x)) / h == 2 * x + h - 3 for x in xs for h in (F(1, 10), F(-1, 3), 2)) and f2(F("4.1")) == F("4.51") and (f2(F("4.1")) - f2(4)) / F(1, 10) == F("5.1"),
        says="(d) $$2x + h - 3$$. (e) 5.1 both ways",
    )
    row = lambda n: (n - 1) // 24 + 1  # noqa: E731
    place = lambda n: (n - 1) % 24 + 1  # noqa: E731
    a(
        3,
        (row(157), place(157)) == (7, 13) and (row(144), place(144)) == (6, 24) and 157 == 6 * 24 + 13 and all(row(n) == ce(F(n, 24)) and 24 * (row(n) - 1) + place(n) == n and 1 <= place(n) <= 24 for n in range(1, 301))
        and row(300) == 13 and place(300) == 12 and (row(1), place(1), row(24), place(24), row(25), place(25)) == (1, 1, 1, 24, 2, 1),
        says="(a) Row 7, place 13. (b) Row 6, place 24",
    )
    g4 = lambda x: 6 - 3 * math.sqrt(x + 4)  # noqa: E731
    a(4, g4(-4) == 6 and g4(0) == 0 and close(g4(5), -3) and close(18 - 3 * math.sqrt(0 + 4), 12) and all(g4(x) <= 6 for x in (-4, -3, 0, 12, 96)), says="(a) $$y = 6 - 3\\sqrt{x + 4}$$")
    strings = [(65, 110), (52, F("137.5")), (44, F("162.5")), (F("32.5"), 220), (26, 275)]
    a(
        5,
        r([F(1, 10), F(2, 10), F(4, 10), F(8, 10), F(16, 10)]) == [2] * 4 and F(1, 10) * 2**10 == F("102.4") and all(length * hz == 7150 for length, hz in strings) and rounds_to(7150 / 330, "21.7")
        and [F(6, 10) * v * v for v in (10, 20, 30, 40)] == [60, 240, 540, 960] and F(6, 10) * 25**2 == 375 and F(6, 10) * 50**2 == 1500,
        says="with 375 N at 25 m/s and 1,500 N at 50 m/s",
    )
    f6 = lambda x: F(2 * x + 3) / F(x - 1)  # noqa: E731
    i6 = lambda x: F(x + 3) / F(x - 2)  # noqa: E731
    a(
        6,
        f6(4) == F(11, 3) and i6(F(11, 3)) == 4 and i6(5) == F(8, 3) and f6(F(8, 3)) == 5 and all(i6(f6(x)) == x for x in xs if x != 1) and all(f6(i6(x)) == x for x in xs if x != 2) and all(f6(x) != 2 for x in xs if x != 1),
        says="(d) No input gives 2",
    )

    def bikes(t):
        t = F(t)
        if t <= 9:
            return 20 - 6 * (t - 6)
        if t < 11:
            return F(2)
        if t <= 13:
            return F(16)
        if t <= 16:
            return 16 - 2 * (t - 13)
        return 10 + 4 * (t - 16)

    ts = [F(k, 60) for k in range(6 * 60, 19 * 60 + 1)]
    a(
        7,
        (bikes(8), bikes(14), bikes(11), bikes(19), bikes(9)) == (8, 14, 16, 22, 2) and (bikes(9) - bikes(6)) / 3 == -6 and (bikes(19) - bikes(16)) / 3 == 4 and rounds_to(float((bikes(19) - bikes(6)) / 13), "0.15")
        and [t for t in ts if bikes(t) == 10] == [F(23, 3), 16] and F(23, 3) == 7 + F(40, 60) and 16 - 2 == 14,
        says="(e) At 7:40 and at 16:00",
    )
    f8 = lambda x: 2 * x + 1  # noqa: E731
    g8 = lambda x: x * x - 4  # noqa: E731
    a(
        8,
        all(f8(g8(x)) == 2 * x * x - 7 and g8(f8(x)) == 4 * x * x + 4 * x - 3 and f8(g8(x)) != g8(f8(x)) and g8(f8(x)) - f8(g8(x)) == 2 * ((x + 1) ** 2 + 1) for x in xs) and f8(g8(1)) == -5 and g8(f8(1)) == 5
        and all(0 < 1 / math.sqrt(x * x + 1) <= 1 for x in (-50, -1, 0, 0.3, 7)),
        says="(b) For no x",
    )
    p9 = lambda x: 2 * (x + 1) * (x - 2) * (x - 5)  # noqa: E731
    a(9, p9(0) == 20 and p9(-1) == p9(2) == p9(5) == 0 and -(4 - 1) * (4 - 3) == -3 and all(x**4 + 1 >= 1 for x in xs) and [x for x in range(-9, 10) if (x - 1) ** 2 * (x - 3) == 0] == [1, 3], says="(a) true. (b) false. (c) true. (d) false. (e) true. (f) true")

    def bill(x):
        x = F(x)
        return F(3, 2) * x if x <= 10 else 15 + F(5, 2) * (x - 10) if x <= 30 else 65 + 4 * (x - 30)

    a(
        10,
        (bill(8), bill(24), bill(40), bill(10), bill(30)) == (12, 50, 105, 15, 65) and bill(F("31.25")) == 70 and F(105, 40) == F("2.625") and 40 * 4 == 160
        and all(bill(x) == F(3, 2) * x + max(0, x - 10) + F(3, 2) * max(0, x - 30) for x in [F(k, 4) for k in range(0, 240)]),
        says="(b) 12, 50 and 105. (c) 31.25 cubic metres",
    )
    a(11, (-3) ** 2 == 9 == 3**2 and len({x**3 for x in range(-20, 21)}) == 41, says="Of these only (f) has an inverse function")
    chirp = [(60, F("12.8")), (90, F("17.0")), (120, F("21.0")), (150, F("25.3")), (180, F("29.4"))]
    m12 = (chirp[4][1] - chirp[0][1]) / 120
    T12 = lambda n: chirp[0][1] + m12 * (n - 60)  # noqa: E731
    a(
        12,
        d([t for _, t in chirp]) == [F("4.2"), F("4.0"), F("4.3"), F("4.1")] and rounds_to(float(m12), "0.1383") and T12(0) == F("4.5") and [T12(n) for n in (90, 120, 150)] == [F("16.95"), F("21.1"), F("25.25")]
        and [chirp[k][1] - T12(chirp[k][0]) for k in (1, 2, 3)] == [F("0.05"), F("-0.1"), F("0.05")] and round(float((20 - F("4.5")) / m12)) == 112 and rounds_to(4.5 + 0.1383 * 112, "20.0"),
        says="(d) About 112",
    )
    r13 = lambda x: F(2 * x * x - 8) / F(x * x - x - 2)  # noqa: E731
    dom13 = [x for x in [F(k, 8) for k in range(-80, 81)] if x not in (-1, 2)]
    a(
        13,
        all(r13(x) == 2 * (x + 2) / (x + 1) for x in dom13) and F(2 * 4, 3) == F(8, 3) and r13(0) == 4 and r13(-2) == 0 and r13(-3) == 1 and r13(F(-3, 2)) == -2 and all(r13(x) != 2 for x in dom13)
        and all((r13(x) > 0) == (x < -2 or x > -1) for x in dom13) and abs(r13(10**6) - 2) < F(1, 10**5),
        says="(f) $$(-\\infty, -2) \\cup (-1, 2) \\cup (2, \\infty)$$",
    )
    a(14, 13 + 6 == 19 and F(1140, 60) == 19 and 21 - 2 == 19 and F(11, 10) * 800 == 880 and 800 + 50 == 850 and 1000 * 800 == 800000, says="(c) $$D(s + 6)$$: 800 at $$s = 13$$")
    P15 = lambda p: -20 * p * p + 200 * p - 320  # noqa: E731
    inv15 = lambda q: 5 - math.sqrt((180 - q) / 20)  # noqa: E731
    a(
        15,
        (P15(2), P15(5), P15(8), P15(3), P15(7)) == (0, 180, 0, 100, 100) and all(P15(p) == -20 * (p - 5) ** 2 + 180 for p in xs) and close(inv15(135), 3.5) and P15(F(7, 2)) == 135 and close(inv15(0), 2) and close(inv15(180), 5)
        and close(inv15(100), 3) and all(close(inv15(float(P15(p))), float(p)) for p in [F(k, 10) for k in range(20, 51)]),
        says="(e) 3.50",
    )
    a(
        16,
        1 - 3 == -2 and F(0 + 1, 0 - 1) == -1 and abs(3 - 1) - 2 == 0 and F(3, 1 + 1) == F(3, 2) and rounds_to(3**0.5, "1.7") and abs(1 - 1) - 2 == -2 and (-1) ** 3 - 3 * (-1) == 2 and 3 * 2 - 2**3 < 0 < 2**3 - 3 * 2,
        says="A is (1), B is (3), C is (5) and D is (7)",
    )
    A17 = lambda t: 30000 + 1200 * t  # noqa: E731
    B17 = lambda t: 30000 * F(104, 100) ** t  # noqa: E731
    a(
        17,
        [A17(t) for t in range(4)] == [30000, 31200, 32400, 33600] and [B17(t) for t in range(4)] == [30000, 31200, 32448, F("33745.92")] and A17(10) == 42000 and round(float(B17(10))) == 44407
        and [round(float(B17(t)), 2) for t in (4, 5, 6, 7)] == [35095.76, 36499.59, 37959.57, 39477.95] and [round(float(B17(t) - A17(t)), 2) for t in (4, 5, 6, 7)] == [295.76, 499.59, 759.57, 1077.95]
        and min(t for t in range(40) if B17(t) - A17(t) > 1000) == 7 and F(4, 100) * 31200 == 1248 and rounds_to(1.04**10, "1.48024"),
        says="(d) In the year 7",
    )
    h18 = lambda x: 1 / F(x * x - 9)  # noqa: E731
    k18 = lambda x: F(x - 3) / F(x * x - 9)  # noqa: E731
    dom18 = [x for x in [F(k, 16) for k in range(-160, 161)] if x not in (-3, 3)]
    a(
        18,
        all(h18(x) > 0 or h18(x) <= F(-1, 9) for x in dom18) and h18(0) == F(-1, 9) and all(k18(x) == 1 / (x + 3) and k18(x) not in (0, F(1, 6)) for x in dom18) and 6 - 2 * 3 == 0 and -20 + 9 == -11,
        says="range all real numbers except 0 and $$\\frac{1}{6}$$",
    )
    T19 = lambda v: 100 * v - 50  # noqa: E731
    H19 = lambda t: min(2000, max(0, 150 * (21 - t)))  # noqa: E731
    vs = [F(k, 1000) for k in range(300, 901)]
    a(
        19,
        (T19(F("0.30")), T19(F("0.90"))) == (-20, 40) and (H19(23), H19(15), H19(5)) == (0, 900, 2000) and F(2000, 150) == 13 + F(1, 3) and 21 - F(40, 3) == 7 + F(2, 3)
        and all(H19(T19(v)) == min(2000, max(0, 10650 - 15000 * v)) and (H19(T19(v)) == 0) == (v >= F("0.71")) and (H19(T19(v)) == 2000) == (v <= F(8650, 15000)) for v in vs) and rounds_to(8650 / 15000, "0.577")
        and H19(T19(F("0.65"))) == 900 and T19(F("0.71")) == 21 and rounds_to(float(T19(F("0.577"))), "7.7"),
        says="(b) 0, 900 and 2,000 watts",
    )
    p20 = lambda x: -x * (x - 2) ** 2 * (x + 3)  # noqa: E731
    a(
        20,
        (p20(-4), p20(-1), p20(1), p20(3)) == (-144, 18, -4, -18) and all((p20(x) >= 0) == (-3 <= x <= 0 or x == 2) for x in [F(k, 8) for k in range(-80, 81)]) and p20(10**3) < 0 and p20(-(10**3)) < 0,
        says="(d) $$[-3, 0] \\cup \\{2\\}$$",
    )
    leap = lambda y: 1 if y % 400 == 0 else 0 if y % 100 == 0 else 1 if y % 4 == 0 else 0  # noqa: E731
    a(
        21,
        [leap(y) for y in (1900, 2000, 2024, 2100)] == [0, 1, 1, 0] and sum(leap(y) for y in range(1901, 2101)) == 49 and 2100 // 4 - 1900 // 4 == 50 and 2100 // 100 - 1900 // 100 == 2 and 2100 // 400 - 1900 // 400 == 1
        and all(sum(leap(y) for y in range(s, s + 400)) == 97 for s in (1, 1583, 1901, 2000)) and 365 + F(97, 400) == F("365.2425") and (2096 - 1904) // 4 + 1 == 49,
        says="(c) 49. (d) 97 leap years, and 365.2425 days on average",
    )
    a(22, all((2 * x) ** 3 == 8 * x**3 and x**3 * 2 * x == 2 * x**4 for x in xs) and 1 + 1 == 2 and (-1) ** 2 + (-1) == 0 and (-2) ** 2 == 2**2, says="(c) Neither in general")
    S23 = lambda n: F(n * (n + 1) * (2 * n + 1), 6)  # noqa: E731
    counts = [1, 5, 14, 30, 55]
    a(
        23,
        [S23(n) for n in range(1, 6)] == counts and d(counts) == [4, 9, 16, 25] and d(d(counts)) == [5, 7, 9] and d(d(d(counts))) == [2, 2] and [c - F(n**3, 3) for n, c in zip(range(1, 6), counts)] == [F(2, 3), F(7, 3), 5, F(26, 3), F(40, 3)]
        and [c - F(n**3, 3) - F(n * n, 2) for n, c in zip(range(1, 6), counts)] == [F(n, 6) for n in range(1, 6)] and S23(8) == 204 == sum(k * k for k in range(1, 9)) and all(S23(n) - S23(n - 1) == n * n for n in range(1, 60))
        and all(S23(n) == sum((n - k + 1) ** 2 for k in range(1, n + 1)) for n in range(1, 30)) and 9 + 4 + 1 == 14,
        says="(c) 204",
    )
    W24 = lambda dd: F(60, dd + 10)  # noqa: E731
    a(
        24,
        all(W24(dd) == 6 / (1 + F(dd, 10)) for dd in range(0, 60)) and (W24(0), W24(10), W24(20), W24(30)) == (6, 3, 2, F(3, 2)) and all(F(60) / W24(dd) - 10 == dd for dd in range(0, 60))
        and (W24(20) - W24(30)) / (20 - 30) == F(-5, 100) and (W24(0) - W24(10)) / (0 - 10) == F(-3, 10) and F(3, 10) / F(5, 100) == 6 and 6 * (1 + F(30, 10)) == 24,
        says="(c) $$d = \\frac{60}{W} - 10$$, and 20 m for 2 litres",
    )


HUBBLE = [
    ("S. Mag.", "0.032", 170), ("L. Mag.", "0.034", 290), ("6822", "0.214", -130), ("598", "0.263", -70), ("221", "0.275", -185), ("224", "0.275", -220), ("5457", "0.45", 200), ("4736", "0.5", 290),
    ("5194", "0.5", 270), ("4449", "0.63", 200), ("4214", "0.8", 300), ("3031", "0.9", -30), ("3627", "0.9", 650), ("4826", "0.9", 150), ("5236", "0.9", 500), ("1068", "1.0", 920),
    ("5055", "1.1", 450), ("7331", "1.1", 500), ("4258", "1.4", 500), ("4151", "1.7", 960), ("4382", "2.0", 500), ("4472", "2.0", 850), ("4486", "2.0", 800), ("4649", "2.0", 1090),
]  # fmt: skip


@page(S + "paper-lab/")
def hubble_lab(a):
    H = [(n, F(r), v) for n, r, v in HUBBLE]
    by = {n: (r, v) for n, r, v in H}
    sr, sv = sum(r for _, r, _ in H), sum(v for _, _, v in H)
    srr, srv = sum(r * r for _, r, _ in H), sum(r * v for _, r, v in H)
    a("table", len(H) == 24 and sr == F("21.873") and sv == 8955)
    neg = [n for n, _, v in H if v < 0]
    a(1, neg == ["6822", "598", "221", "224", "3031"] and min(v for _, _, v in H) == -220 == by["224"][1] and round(32000 * 3.26, -3) == 104000 and rounds_to(2.0 * 3.26, "6.5") and F(2) / F("0.032") == F("62.5") and 24 / 46 > 0.5 and [n for n, r, _ in H if r == 2] == ["4382", "4472", "4486", "4649"], says="(a) Five, and 224 fastest at 220 km/s")
    at = lambda x: [v for _, r, v in H if r == F(x)]  # noqa: E731
    a(2, at("0.9") == [-30, 650, 150, 500] and len(at("2.0")) == 4 and len(at("0.275")) == len(at("0.5")) == len(at("1.1")) == 2 and 650 + 30 == 680 and 680 > sv / 24, says="(b) 680 km/s")
    a(3, 500 * 0 == 0, says="(a) $$v = K\\,r$$, proportional, one parameter")
    near, mid, far = [x for x in H if x[1] < F("0.5")], [x for x in H if F("0.5") <= x[1] <= 1], [x for x in H if x[1] > 1]
    g = lambda grp: (sum(r for _, r, _ in grp), sum(v for _, _, v in grp), len(grp))  # noqa: E731
    a(
        4,
        g(near) == (F("1.543"), 55, 7) and g(mid) == (F("7.03"), 3250, 9) and g(far) == (F("13.3"), 5650, 8) and [round(float(x[0] / x[2]), 2) for x in map(g, (near, mid, far))] == [0.22, 0.78, 1.66]
        and [round(x[1] / x[2]) for x in map(g, (near, mid, far))] == [8, 361, 706] and [round(float(x[1] / x[0])) for x in map(g, (near, mid, far))] == [36, 462, 425] and abs(462 - 425) / 425 < 0.1
        and 500 * F("0.22") == 110 and 500 * F("1.66") == 830 and 280 > 2 * 110 and 2.9 < 830 / 280 < 3.1,
        says="(b) 36, 462 and 425",
    )
    q = [v / r for _, r, v in H]
    a(
        5,
        round(150 / 0.9) == 167 and 920 / 1 == 920 and round(-30 / 0.9) == -33 and int(170 / 0.032) == 5312 and int(290 / 0.034) == 8529 and round(float(sum(q) / 24)) == 812 and round(float(sum(q[2:]) / 22)) == 257
        and round(float((q[0] + q[1]) / sum(q)) * 100) == 71 and abs(24 * 812 - 19490) < 5 and 5312 + 8529 == 13841,
        says="(a) 167, 920 and −33",
    )
    a(6, round(float(sv / sr)) == 409 and rounds_to(float(sr / 24), "0.91") and round(sv / 24) == 373 and round(409 * 21.873) == 8946, says="(a) $$K \\approx 409$$")
    G = [(F("0.22"), 8), (F("0.78"), 361), (F("1.66"), 706)]
    Sg = lambda k: sum((v - k * r) ** 2 for r, v in G)  # noqa: E731
    grr, grv, gvv = sum(r * r for r, _ in G), sum(r * v for r, v in G), sum(v * v for _, v in G)
    a(
        7,
        (Sg(300), Sg(400), Sg(500)) == (62757, 10565, 26621) and (grr, grv, gvv) == (F("3.4124"), F("1455.3"), 628821) and [r * r for r, _ in G] == [F("0.0484"), F("0.6084"), F("2.7556")]
        and [r * v for r, v in G] == [F("1.76"), F("281.58"), F("1171.96")] and all(Sg(k) == grr * k * k - 2 * grv * k + gvv for k in range(0, 900, 37)) and rounds_to(float(grv / grr), "426.5")
        and rounds_to(float(srr), "29.518") and rounds_to(float(srv), "12513.7") and round(float(srv / srr)) == 424 and round(12513.7 / 29.518) == 424 and all(Sg(grv / grr) <= Sg(k) for k in range(0, 900)),
        says="(c) $$K \\approx 426.5$$",
    )
    a(8, (415 <= 424 <= 515) and not (453 <= 424 <= 573) and 453 - 424 == 29 and 24 - 4 == 20 and 9 - 4 == 5 and 500 * F("0.275") - 300 == F("-162.5"), says="(c) −162.5 km/s")
    virgo = H[20:]
    vrr, vrv = sum(r * r for _, r, _ in virgo), sum(r * v for _, r, v in virgo)
    a(
        9,
        (vrr, vrv) == (16, 6480) and rounds_to(float(srr - vrr), "13.518") and rounds_to(float(srv - vrv), "6033.7") and round(float((srv - vrv) / (srr - vrr))) == 446 and round(float(vrr / srr) * 100) == 54
        and F(3240, 8) == 405 and round((13.518 * 446 + 16 * 405) / 29.518) == 424 and 513 > 465 and 446 > 424,
        says="(b) $$K \\approx 446$$",
    )
    res = [v - 424 * r for _, r, v in H]
    signs = "".join("+" if x > 0 else "−" for x in res)
    a(
        10,
        [round(float(by[n][1] - 424 * by[n][0])) for n in ("224", "3031", "1068", "5055", "4382", "4649")] == [-337, -412, 496, -16, -348, 242] and round(float(sum(abs(x) for x in res) / 24)) == 178
        and signs.count("+") == 12 and signs == "++−−−−+++−−−+−++−+−+−+−+" and sum(1 for x, y in zip(signs, signs[1:]) if x != y) == 14 and round(424 * 0.91) == 386 and 920 > 2 * 424 and 242 + 348 == 1090 - 500
        and [round(424 * float(by[n][0])) for n in ("224", "3031", "5055")] == [117, 382, 466],
        says="(a) −337, −412, +496, −16, −348 and +242",
    )
    a(
        11,
        F(1800 - 75, 500) == F("3.45") and F(1300 - 115, 500) == F("2.37") and F(650 + 110, 500) == F("1.52") and F(-25 + 65, 500) == F("0.08") and F(300 + 10, 500) == F("0.62") and F(150, 500) == F("0.3")
        and round(0.3 / 3.45 * 100) == 9 and 0.45 < 0.3 / 0.62 < 0.5 and (40 - 150, 40 + 150) == (-110, 190) and F(190, 500) == F("0.38"),
        says="(b) 3.45, 2.37 and 1.52, as printed",
    )
    a(12, F(3910, 500) == F("7.82") and rounds_to(7.82 / 2.0, "3.9") and rounds_to(3910 / 1090, "3.6") and round(3910 / 7) == 559 and round((559 - 500) / 500 * 100) == 12 and round(745 / 1.4) == 532, says="(a) 7.82")
    secs = 3.086e19 / 500
    a(13, sig(secs, 3) == 6.17e16 and rounds_to(secs / 3.156e7 / 1e9, "1.96") and 4.5 > 2 * 1.96, says="(b) About 2 thousand million years")
    a(14, round(500 / 7) == 71 and rounds_to(7 * 1.96, "13.7") and 3 < 13.7 / 4.5 < 3.1, says="(b) Still proportional, with $$K \\approx 71$$")

    def tot(c):
        k = sum(r * (v - c) for _, r, v in H) / srr
        return sum((v - c - k * r) ** 2 for _, r, v in H), k

    best = min(range(-200, 201, 10), key=lambda c: tot(c)[0])
    a(
        "code",
        best == -40 and round(float(tot(best)[1])) == 454 and round(float(tot(0)[0])) == 1206403 and round(float(tot(best)[0])) == 1193447 and 0.005 < 1 - float(tot(best)[0] / tot(0)[0]) < 0.015
        and round(float((srv - vrv) / (srr - vrr))) == 446 and [round(float(sum(abs(v - k * r) for _, r, v in H) / 24)) for k in (424, 500)] == [178, 196] and sum(1 for _, r, v in H if v - 500 * r > 0) == 9,
        says=["`409 424`, then `446`, then `424 178 12 12` and `500 196 9 15`", "`-40 454` and then `1206403 1193447`"],
    )
