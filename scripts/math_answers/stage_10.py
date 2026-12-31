"""Answer checks of Stage 10, Integral calculus."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to

S = "/math/integral-calculus/"


def _all(pairs):
    """True when every (value, shown) pair rounds as shown."""
    return all(rounds_to(value, shown) for value, shown in pairs)


def _area(f, a, b, n=2000):
    """The area below f from a to b, by the mixture (2M + T)/3 of lesson 10.1, Problem 13."""
    h = (b - a) / n
    middle = h * math.fsum(f(a + (k + 0.5) * h) for k in range(n))
    trapezoid = h * (math.fsum(f(a + k * h) for k in range(1, n)) + (f(a) + f(b)) / 2)
    return (2 * middle + trapezoid) / 3


def _sums(f, a, b, n):
    """Left, right, trapezoid and midpoint sum with n equal pieces."""
    h = (b - a) / n
    ends = [f(a + k * h) for k in range(n + 1)]
    left, right = h * math.fsum(ends[:-1]), h * math.fsum(ends[1:])
    return left, right, (left + right) / 2, h * math.fsum(f(a + (k + 0.5) * h) for k in range(n))


# ----- 10.1 adding up change -----


def _table101(xs, fs):
    """Lower wall, trapezoid sum and upper wall of a table."""
    pieces = [(b - a, u, v) for a, b, u, v in zip(xs, xs[1:], fs, fs[1:])]
    return tuple(sum(w * g(u, v) for w, u, v in pieces) for g in (min, lambda u, v: (u + v) / 2, max))


@page(S + "adding-up-change/")
def _(a):
    exp, ln, sqrt = math.exp, math.log, math.sqrt
    ferry = lambda t: 8 * (1 - exp(-t / 720))
    true = 14400 - 5760 * (1 - exp(-2.5))
    log = [F(s) for s in ("0", "2.73", "4.52", "5.71", "6.49", "7", "7.34")]
    a("opening, the log", all(rounds_to(ferry(300 * k), f"{float(v):.2f}") for k, v in enumerate(log)) and rounds_to(true, "9112.8"), says="| m/s | 0 | 2.73 | 4.52 | 5.71 | 6.49 | 7.00 | 7.34 |")
    low, mean, high = _table101([300 * k for k in range(7)], log)
    a("opening, three answers", (low, mean, high) == (7935, 9036, 10137) and rounds_to((9100 - 9036) / 7.34, "9"), says="That makes 7,935 metres.")
    a("opening, the captain's answer", _sums(ferry, 0, 1800, 30)[2] > 9109 and _sums(ferry, 0, 1800, 30)[3] < 9115 and 9100 < true < 9300, says="between 9,109 and 9,115 metres from the pier")
    a("step 1, the columns", [v * 300 for v in log] == [0, 819, 1356, 1713, 1947, 2100, 2202], says="| 25 | 30 | 2,100 | 2,202 |")
    mids = [1.50, 3.72, 5.18, 6.14, 6.77, 7.19]
    a("step 2, the paper strip", all(rounds_to(ferry(300 * (k + 0.5)), f"{v:.2f}") for k, v in enumerate(mids)) and close(sum(mids), 30.5) and close(30.5 * 300, 9150), says="M_6 = 30.50 \\cdot 300 = 9{,}150")
    a("step 3, the climb", close(7.34 * 300, 2202) and 1.36 < 10 / 7.34 < 1.37 and 1800 / 1.36 > 1300, says="at most 10/7.34 = 1.36 seconds long")
    rows = {n: _sums(ferry, 0, 1800, n) for n in (6, 30, 180)}
    a("step 4, the table", [f"{v:,.0f}" for n in (6, 30, 180) for v in rows[n]] == "7,935 10,138 9,037 9,151 8,889 9,330 9,110 9,114 9,076 9,149 9,113 9,113".split(), says="| 30 | 8,889 | 9,330 | 9,110 | 9,114 |")
    a("step 4, the walls with 30 pieces", rounds_to((rows[30][1] - rows[30][0]) / 10, "44") and rows[30][3] - rows[30][2] < 5, says="The two inner ones are less than five.")
    rise = lambda x: 6.5 * (1 - exp(-x / 2.5))
    exact = 6.5 * (8 - 2.5 * (1 - exp(-3.2)))
    ten, twenty = [[abs(v - exact) for v in _sums(rise, 0, 8, n)] for n in (10, 20)]
    a("step 4, the visual", all(1.9 < ten[k] / twenty[k] < 2.1 for k in (0, 1)) and all(3.9 < ten[k] / twenty[k] < 4.1 for k in (2, 3)) and close(_area(lambda x: 6.5 * x * exp(1 - x), 0, 8), 6.5 * math.e * (1 - 9 * exp(-8)), rel=1e-7) and close(_area(lambda x: 5 * math.cos(math.pi * x / 6), 0, 8), 30 / math.pi * math.sin(4 * math.pi / 3), rel=1e-7), says="divides the miss of the other two by four")
    a("step 6, the engine", 4 * 30 - F(5, 2) * 40 == 20 and 4 * 30 + F(5, 2) * 40 == 220, says="= 120 - 100 = 20")
    a("step 7, offset and jitter", close(0.3 * 1800, 540) and close(0.3 * 3600, 1080) and 540 > 100 * (rows[30][3] - rows[30][2]) and close(0.05 * 1800, 90) and rounds_to(90 / sqrt(30), "16") and rounds_to(90 / sqrt(1800), "2"), says="With e = 0.05 and thirty pieces that is 16 metres")
    f = lambda x: 1 / x
    a("derivation, ln 1.2", [f"{_sums(f, 1, 1.2, n)[k]:.5f}" for n in (1, 2, 10, 100) for k in (1, 0, 3)] == "0.16667 0.20000 0.18182 0.17424 0.19091 0.18219 0.18067 0.18400 0.18232 0.18215 0.18249 0.18232".split() and rounds_to(ln(1.2), "0.182322"), says="| 100 | 0.18215 | 0.18249 | 0.18232 |")
    a("derivation, the bound", all(abs(_sums(ferry, 0, 1800, n)[k] - true) <= 8 / 720 * 1800 * (1800 / n) / 2 for n in (6, 30, 180) for k in (0, 1)), says="\\frac{K\\,(b - a)\\,h}{2}")

    ts = [F(s) for s in ("0", "0.1", "0.2", "0.4", "0.6", "0.8", "1", "1.5", "2", "3", "4", "5", "6")]
    fl = [F(s) for s in ("0", "6.4", "5.2", "3.6", "2.5", "1.9", "1.5", "1", "0.7", "0.4", "0.2", "0.1", "0")]
    first, rest = _table101(ts[:7], fl[:7]), _table101(ts[6:], fl[6:])
    a("example 1, (a)", first[1] == F("3.17") and rest[1] == F("2.10") and rounds_to(F("3.17") / F("5.27"), "0.60"), says="the ratio is 3.17/5.27 = 0.60")
    a("example 1, (b), the walls", (first[0], first[2], rest[0], rest[2]) == (F("2.42"), F("3.92"), F("1.55"), F("2.65")) and rounds_to(F("3.92") / F("5.47"), "0.72"), says="3.92/5.47 = 0.72")
    slopes = [(v - u) / (t - s) for s, t, u, v in zip(ts[1:], ts[2:], fl[1:], fl[2:])]
    a("example 1, (b), the bowl", slopes == sorted(slopes) and first[1] + F("0.32") == F("3.49") and F("3.49") / F("5.04") < F("0.7") and rounds_to(F("3.49") / F("5.04"), "0.692"), says="\\frac{3.49}{3.49 + 1.55} = 0.692")
    a("example 1, (c)", close(1.5 * 0.5 + 2.25 * 0.5, 1.875) and rounds_to(1.875 / 3.975, "0.47"), says="1.875/3.975 = 0.47")
    gaps = sorted(((t - s) * abs(v - u), float(s)) for s, t, u, v in zip(ts, ts[1:], fl, fl[1:]))[::-1]
    a("example 1, (d)", [(float(g), s) for g, s in gaps[:3]] == [(0.64, 0.0), (0.32, 0.2), (0.3, 2.0)], says="0.64 for the first piece, 0.32 for the piece from 0.2 to 0.4, then 0.30")

    power = [F(s) for s in ("-0.4", "0.2", "1.4", "2.4", "2.2", "1", "-0.8", "-1.8", "-1", "-0.5")]
    pieces = [u + v for u, v in zip(power, power[1:])]
    a("example 2, (b)", sum(pieces) == F("6.3") and sum(power) - (power[0] + power[-1]) / 2 == F("3.15"), says="3.0 + 6.3 = 9.3")
    a("example 2, (c)", pieces[:4] == [F("-0.2"), F("1.6"), F("3.8"), F("4.6")] and 3 + sum(pieces[:4]) == F("12.8") and rounds_to(2 * 1 / 1.8, "1.11") and rounds_to(0.8 / 2 * (2 - 2 / 1.8), "0.36") and rounds_to(10 - 0.8 / 2 * (2 - 2 / 1.8) + float(sum(pieces[6:])), "2.74"), says="| 24 | −1.5 | 2.74 |")
    t = (2.4 - sqrt(5.76 - 0.36)) / 0.1
    a("example 2, (d)", close(2.4 * t - 0.05 * t * t, 1.8) and rounds_to(t, "0.762") and rounds_to(60 * t, "46"), says="The battery is full at 12:46.")
    out1, in1 = 0.4 / 2 * (2 * 0.4 / 0.6), 0.2 / 2 * (2 * 0.2 / 0.6)
    in2, out2 = 1 / 2 * (2 / 1.8), 0.8 / 2 * (2 - 2 / 1.8)
    a("example 2, (e)", _all([(out1, "0.27"), (in1, "0.07"), (in2, "0.56"), (out2, "0.36"), (in1 + 13.2 + in2, "13.82")]) and close(in1 + 13.2 + in2 - out1 - out2 - 6.9, 6.3) and rounds_to(2.74 + 7.53 - 3, "7.27"), says="only 7.27, because it was full")

    lake = [F(s) for s in "312.0 312.3 311.9 312.1 312.5 312.2 311.8 312.0 312.4 312.1 312.2 311.9 312.1".split()]
    climb = lambda step: sum(max(v - u, 0) for u, v in zip(lake[::step], lake[step::step]))
    a("example 3", (climb(1), climb(4), climb(12)) == (F("1.8"), F("0.5"), F("0.1")) and [600 * climb(k) for k in (1, 4, 12)] == [1080, 300, 60], says="| 4 s | 0.5 m | 300 m |")
    a("mistakes, the plain mean", rounds_to(sum(fl) / 13, "1.81") and 10.8 < 6 * float(sum(fl)) / 13 < 11, says="the plain mean of the 13 readings is 1.81")

    p1 = _sums(lambda x: 12 / x, 1, 4, 3)
    a(1, _all(list(zip(p1, ["22", "13", "17.5", "16.23"]))) and 16.22 < p1[3] < 12 * ln(4) < 17.5 and close(9 * 3 / 270, 0.1), says="(a) 22, 13 and 17.5. (b) 16.23. (c) Left and trapezoid are too large, right and midpoint too small. The value lies between 16.22 and 17.5. (d) 270 pieces.")
    p2 = sum(F(1, 4) * (2 + F(k, 4)) ** 2 for k in range(8))
    a(2, rounds_to(p2, "17.19") and rounds_to(F(56, 3), "18.67") and close(float(p2), _sums(lambda x: x * x, 2, 4, 8)[0]), says="(a) x² from 2 to 4 in 8 pieces. (b) k from 1 to 8, and k + ½ in the place of k. (c) See the solution. (d) It has one column too many. Here that column is empty.")
    shapes = {"A": lambda x: x * x, "B": lambda x: math.sin(x / 2), "C": lambda x: (2 - x) ** 2, "D": lambda x: math.cos(x / 2)}
    sides = {k: ["small" if v < _area(g, 0, 2) else "large" for v in _sums(g, 0, 2, 5)] for k, g in shapes.items()}
    a(3, sides == {"A": ["small", "large", "large", "small"], "B": ["small", "large", "small", "large"], "C": ["large", "small", "large", "small"], "D": ["large", "small", "small", "large"]}, says="Rising: the left sum is too small and the right sum too large. Falling: the other way round. Bowl: the trapezoid sum is too large and the midpoint sum too small. Dome: the other way round.")
    a.words(4)
    wave = lambda x: 1 + math.cos(2 * math.pi * x)
    a(5, all(close(_sums(wave, 0, 2, n)[3], v, abs_=1e-9) for n, v in ((1, 4), (2, 0), (4, 2))) and close(_area(wave, 0, 2), 2), says="(a) False. (b) False. (c) False. (d) False. (e) True.")
    s6 = _table101([3 * k for k in range(7)], [0, 4, 7, 9, 10, 6, 0])
    a(6, s6 == (78, 108, 138) and close(108 / 18 * 3.6, 21.6), says="(a) 108 metres. (b) 78 and 138 metres, with 20 · 3 = 60 between them. (c) The upper one. (d) 9 metres.")
    rain = [(12, F(10, 60)), (48, F(5, 60)), (20, F(15, 60)), (4, F(30, 60))]
    a(7, sum(r * h for r, h in rain) == 13 and 13 * 40 == 520 and F(300, 40) == 6 + 20 * F(45, 600) and (12 + 48 + 20 + 4) / 4 == 21, says="(a) 13 millimetres. (b) 520 litres. (c) After 19.5 minutes. (d) The pieces have different lengths, and the mean must be weighed with them.")
    allowed = lambda level: 8 / 2 ** ((level - 85) / 3)
    day = [(82, 4), (88, 2), (94, 1), (97, 0.5)]
    a(8, [allowed(v) for v, _ in day] == [16, 4, 1, 0.5] and sum(h / allowed(v) for v, h in day) == 2.75 and rounds_to(sum(h / allowed(v - 15) for v, h in day), "0.086") and allowed(67) == 512, says="(a) 16, 4, 1 and ½ hours. (b) No. The shares add up to 2.75. (c) The used share of the allowance per hour, 1/A(L). (d) To 0.086.")
    mill = [8, 10, 12, 12, 10, 8, 6]
    s9 = _table101([F(k, 12) for k in range(7)], mill)
    a(9, sum(mill) * 5 == 330 and F(66 * 5, 60) == F(11, 2) and rounds_to(s9[1], "4.92") and s9[2] - s9[0] == F(10, 12) and rounds_to((s9[2] - s9[0]) / 2, "0.42") and (sum(mill[:-1]), sum(mill[1:])) == (60, 58), says="(a) 12 km/h for half an hour are 6 km. (b) Minutes against hours, and seven columns for six pieces. (c) The size is possible. Only the count of the pieces shows the mistake. (d) 4.92 km, off by at most 0.42 km.")
    a(10, _all([(53000 * 85 / 1e6, "4.505"), (62000 * 85 / 1e6, "5.27"), (57500 * 85 / 1e6, "4.89"), ((5.27 - 4.51) / 2, "0.38"), (4.9 - 0.8, "4.1")]), says="(a) Between 4.5 and 5.3 million barrels. (b) 4.89 million, which is the published number. (c) Below it. (d) 0.49 million against 0.38 million. In the measuring of the rates. (e) 4.1 million.")
    cube = lambda n: [F(v) for v in (F(1, 4) * (1 - F(1, n)) ** 2, F(1, 4) * (1 + F(1, n)) ** 2)]
    a(11, all([F(sum(k**3 for k in r), n**4) for r in (range(n), range(1, n + 1))] == cube(n) and sum(cube(n)) / 2 == F(1, 4) + F(1, 4 * n * n) for n in (1, 2, 5, 10)) and cube(10) == [F("0.2025"), F("0.3025")], says="(a) ¼(1 + 1/n)². (b) ¼(1 − 1/n)². (c) 0.3025 and 0.2025. The number is ¼. (d) A quarter for the trapezoid sum, about half for the right sum.")
    big, small = lambda n: n * (2 ** (1 / n) - 1), lambda n: n * (1 - 2 ** (-1 / n))
    a(12, _all([(big(1), "1"), (small(1), "0.5"), (big(10), "0.7177"), (small(10), "0.6697"), (big(100), "0.6956"), (small(100), "0.6908"), (2**0.1, "1.071773"), (4 * (2**0.25 - 1) / 4, "0.189")]), says="(a) qᵏ(q − 1). The columns are worth q − 1 and 1 − 1/q. (b) See the table. (c) The sums are the same. (d) The stretch from a to ab is worth as much as the one from 1 to b.")
    L6, R6, T6, M6 = rows[6]
    a(13, _all([(L6, "7935.0"), (R6, "10138.0"), (T6, "9036.5"), (M6, "9150.9"), (7.343 * 150, "1101.5"), (9112.8 - 7935.0, "1177.8"), ((2 * 9150.9 + 9036.5) / 3, "9112.8"), ((2 * 16.2286 + 17.5) / 3, "16.6524"), (12 * ln(4), "16.6355")]) and rounds_to(ferry(1800), "7.343") and 1101.5 / 1177.8 > 0.9, says="(a) See the solution. (b) 1,101.5 against 1,177.8. The repaired left sum is T. (c) 76.3 too small, 38.1 too large. (d) (2M + T)/3 = 9,112.8. (e) 16.652, off by 0.017.")

    g = 9.81
    acc = g * math.sin(math.radians(1))
    a("paper, one degree", _all([(math.sin(math.radians(1)), "0.017452"), (acc, "0.1712"), (acc * 10, "1.712"), (acc * 50, "8.56"), (acc * 1800, "308")]), says="½ · 10 · 1.712 = 8.56 metres")
    a("paper, doublings", _all([(acc * t * t / 2, v) for t, v in ((10, "8.56"), (20, "34.2"), (40, "137"), (80, "548"))]), says="| metres | 8.56 | 34.2 | 137 | 548 |")
    a("paper, windows", _all([(acc * 2, "0.342"), (5 * 0.3424, "1.71"), (60 * acc * 2, "20.5"), (acc * 7200, "1233")]), says="60 · 0.342 = 20.5 metres in place of 1,233")
    s = [0, 3, 5, 7]
    v = [2, 2 + s[1], 2 + s[1] + s[2], 2 + s[1] + s[2] + s[3]]
    a("paper, work it (a) and (b)", sum(v) == 4 * 2 + 3 * s[1] + 2 * s[2] + s[3] and close(199 * 200 / 2 * 0.0001, 1.99), says="s · 199 · 200/2 · 0.0001 = 1.99s")
    rate = math.radians(0.01)
    a("paper, work it (d)", _all([(rate, "0.0001745"), (g * rate * 1800, "3.08"), (g * rate * 60**3 / 6, "61.6")]) and close(9.81 * 0.0001745 * 36000, 61.6, rel=1e-3), says="= 61.6 metres")


# ----- 10.2 the definite integral -----


@page(S + "the-definite-integral/")
def _(a):
    exp, ln, sqrt, sin, cos, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.pi
    depth, layer = lambda x: x * x / 12, lambda y: 6 - sqrt(12 * y)
    a("opening, Ana and Ben", _all([(_sums(depth, 0, 6, 6)[2], "6.08"), (_sums(layer, 0, 3, 3)[2], "6.64"), (layer(1), "2.536"), (layer(2), "1.101"), (depth(1), "0.083"), (depth(5), "2.083")]), says="0, 0.083, 0.333, 0.75, 1.333, 2.083 and 3")
    low = lambda n: 6 * (1 - F(1, n)) * (1 - F(1, 2 * n))
    high = lambda n: 6 * (1 + F(1, n)) * (1 + F(1, 2 * n))
    a("step 1, the walls", all(low(n) == F(6, n) * sum(F(6 * k, n) ** 2 / 12 for k in range(n)) and high(n) - low(n) == F(18, n) for n in (3, 6, 24, 60)) and _all([(low(6), "4.583"), (high(6), "7.583"), (low(60), "5.851"), (high(60), "6.151"), (low(600), "5.985"), (high(600), "6.015"), (low(6000), "5.9985"), (high(6000), "6.0015")]), says="| 6,000 | 5.9985 | 6.0015 |")
    a("step 3, 300 layers", rounds_to(_sums(layer, 0, 3, 300)[2], "6.001"), says="With 300 layers, Ben has 6.001.")
    a("step 5, the known shapes", close(_area(lambda x: x - 4, 0, 10), 10) and close(0.5 * 36 - 0.5 * 16, 10) and close(_area(lambda x: x * x, 0, 3), 9), says="is a triangle of 8 below the axis and one of 18 above it, so it is 10")
    a("step 5, powers", all(rounds_to(_area(lambda x, p=p: x**p, 0, 2), f"{2 ** (p + 1) / (p + 1):.4f}") for p in (0, 1, 2, 3, 4, 1.5)), says="\\int_0^b x^p\\,dx = \\frac{b^{p+1}}{p+1}$$")
    a("step 7, the level", rounds_to(sqrt(12), "3.46"), says="c²/12 = 1 gives c = 3.46 metres")
    fermat = lambda q, p, b: b ** (p + 1) * (1 - q) / (1 - q ** (p + 1))
    a("derivation, Fermat", all(abs(fermat(0.99999, p, 3) / (3 ** (p + 1) / (p + 1)) - 1) < 1e-4 for p in (0.5, 1, 2, 5)) and close(fermat(0.8, 0.5, 10), sum(sqrt(10 * 0.8**k) * 10 * 0.8**k * 0.2 for k in range(400))) and rounds_to(0.8**1.5, "0.716"), says="b^{p+1}\\,\\frac{1 - q}{1 - q^{p+1}}")
    a("derivation, Ben's layers", close(sqrt(12) * F(2, 3) * 3**1.5, 12) and close(sqrt(324), 18), says="= \\tfrac23\\sqrt{324} = 12$$, and 18 − 12 = 6")

    D = lambda s: 12 + 6 * cos(pi * s / 12)
    night = _area(D, -6, 6)
    a("example 1, (a)", close(_area(D, 0, 24), 288) and close(288 * 3.75, 1080), says="this makes 1,080 kilowatt-hours a day")
    a("example 1, (b)", rounds_to(12 * cos(pi / 4), "8.485") and 180 < night < 194.94 and 144 + 6 * 12 * cos(pi / 4) < 194.94 and 2.5 * 180 == 450 and 2.5 * 194.94 < 488 and rounds_to(24 / pi, "7.64"), says="between 450 and 488 kilowatt-hours")
    a("example 1, (c)", close(120 * 45, 5400) and close(120 * 48.8, 5856) and _all([(15000 / 5856, "2.6"), (15000 / 5400, "2.8"), (3.75 * 194.94, "731")]), says="between 5,400 and 5,856")
    plate = [(0, 700), (0.15, 350), (0.3, 700), (0.45, 1650), (0.6, 1500), (0.7, 0)]
    push = [(t - s) * ((u + v) / 2 - 700) for (s, u), (t, v) in zip(plate, plate[1:])]
    v1, v2 = 155 / (700 / 9.8), 148 / (700 / 9.8)
    a("example 2", close(sum(push), 155) and close(push[0] + push[1], -52.5) and _all([(push[2], "71.25"), (push[3], "131.25"), (v1, "2.17"), (v1**2 / 19.6, "0.240"), (v2, "2.072"), (v2**2 / 19.6, "0.219"), (71.25 + 131.25 + 800**2 / 30000, "224"), (700**2 / 30000, "16")]), says="Together: 155 newton-seconds.")
    H, p, P = (6, 11, 4, 3), (F("0.1"), F("0.3"), F("0.6"), F("0.3")), (F("0.2"), F("0.4"), F(2), F("0.6"))
    energy, cost = sum(h * w for h, w in zip(H, P)), sum(h * w * q for h, w, q in zip(H, P, p))
    a("example 3", sum(h * q for h, q in zip(H, p)) == F("7.2") and energy == F("15.4") and energy * F("0.3") == F("4.62") and cost == F("6.78") and cost - F("4.62") == F("2.16") and rounds_to(cost / energy, "0.44"), says="&= 0.12 + 1.32 + 4.80 + 0.54 ")
    a("mistakes, the shifted root", _area(sqrt, 1, 4) > _area(sqrt, 0.0001, 3), says="the root is higher on the way from 1 to 4 than on the way from 0 to 3")

    a(1, _all([(_area(lambda x: 2 * x - 4, -3, 5), "-16"), (8 * pi, "25.13"), (_area(lambda x: x, 0, 2) + _area(lambda x: x, 0, 3), "6.5")]), says="(a) 15 (b) −16 (c) 8π ≈ 25.13 (d) 6.5 (e) 0")
    f = lambda x: 2.5 if x < 4 else -1.2
    a(2, close(4 * 2.5, 10) and close(4 * 2.5 - 5 * 1.2, 4) and 4 - 10 == -6 and 2 * 4 - 5 * -3 == 23 and 4 + 9 == 13 and f(5) < 0, says="(a) −6 (b) 6 (c) 23 (d) 13 (e) Cannot be found. (f) It is negative somewhere between 4 and 9.")
    n = 2000
    a(3, abs(sum((k / n) ** 4 for k in range(1, n + 1)) / n - 0.2) < 1e-3 and abs(sum(sqrt(9 * k / n) for k in range(1, n + 1)) * 9 / n - 18) < 0.02 and rounds_to(sum(100 / (100**2 + k * k) for k in range(1, 101)), "0.7829") and rounds_to(pi / 4, "0.7854"), says="(a) $$\\int_0^1 x^4\\,dx = \\tfrac15$$ (b) $$\\int_0^9 \\sqrt x\\,dx = 18$$ (c) $$\\int_0^1 x^3\\,dx = \\tfrac14$$ (d) $$\\int_0^1 \\tfrac{1}{1 + x^2}\\,dx$$")
    osc = _area(lambda u: sin(u) / u**2, 1, 400, 200000)
    a(4, rounds_to(osc, "0.504") and close(6 * F(2, 3), 4), says="(a) Yes, 0. (b) No, there is no upper sum. (c) Yes, 4. (d) No. (e) Yes.")
    a(5, abs(_area(lambda x: x**3 * cos(x), -1, 1)) < 1e-12 and (0 * 2 + 10 * 8) / 10 == 8, says="(a) False. (b) True. (c) False. (d) True. (e) True. (f) False.")
    a(6, 21 * 3600 * 120 / 2 == 4536000 and 10.5 * 3600 * 60 / 2 == 1134000 and rounds_to(F(72, 132) * 21, "11.45") and rounds_to(1.44 * 120 / 132, "1.309") and rounds_to(0.5 * 11.4545 * 3600 * 72 / 1000, "1484.5"), says="(a) 4.54 million cubic metres. (b) 1.13 million cubic metres. (c) The tip has half the height and half the width. (d) By 31 per cent.")
    wait = _table101((0, 2, 5, 10, 20, 30), (F(1), F("0.7"), F("0.4"), F("0.2"), F("0.05"), F(0)))[1]
    a(7, wait == F("6.35") and close(0.7 - 0.1 * 2, 0.5), says="(a) Count the bars that a vertical line at t meets. (b) Bars of the height 1/10 have the mean as their total area. (c) About 6.35 minutes. (d) The middle caller waits 4 minutes, the mean is 6.35.")
    a(8, close(1280 + 24 * F(1024, 3), 9472) and 9472 / 64 == 148 and 20 + 24 * 8 == 212 and rounds_to((16 / 3) ** 2, "28.4"), says="(a) 20, 116 and 212 °C. (b) 148 °C. (c) 32 degrees too low, because the curve bends like a dome. (d) After 28.4 minutes.")
    bell = lambda x: exp(-x * x)
    a(9, 2 * F(27, 3) == 18 and rounds_to(F(14, 3), "4.67") and rounds_to(2 * sqrt(3), "3.46") and _all([(exp(-1), "0.368"), (_area(bell, 0, 1), "0.747"), (_sums(bell, 0, 1, 2)[2], "0.731"), (_sums(bell, 0, 1, 2)[3], "0.755")]), says="(a) Wrong, 18. (b) Wrong, 8/3. (c) Wrong, 14/3. (d) Right.")
    gini = lambda xs, ys: 1 - 2 * _table101(xs, ys)[1]
    fifths = [F(k, 5) for k in range(6)]
    a(10, close(gini(fifths, [x * x for x in fifths]), 0.32) and close(gini([0, F("0.8"), 1], [0, F("0.5"), 1]), 0.3) and close(gini([0, F("0.3"), 1], [0, 0, 1]), 0.3) and [100 * (y * y - x * x) for x, y in zip(fifths, fifths[1:])] == [4, 12, 20, 28, 36] and F(3 - 1, 3 + 1) == F(1, 2) and close(1 - 0.9**3, 0.271), says="(a) 0, 0.04, 0.16, 0.36, 0.64, 1. (b) 0.32, too small. (c) ⅓. (d) (p − 1)/(p + 1), p = 3, 27.1 per cent. (e) No.")
    left = (math.e - 1) * 0.1 / (exp(0.1) - 1)
    a(11, _all([(0.1 / (exp(0.1) - 1), "0.950833"), (left, "1.633799"), (math.e - 1 - left, "0.0845"), (0.05 * (math.e - 1), "0.0859")]) and close(left, _sums(exp, 0, 1, 10)[0]), says="(a) A geometric sum. (b) See the solution. (c) It goes to 1, and the integral is $$e^b - e^a$$. (d) By 0.0845. The correction says 0.0859.")
    places = {F(k, q) for q in range(1, 5) for k in range(q + 1)}
    a(12, len(places) == 7 and len({x for x in places if x.denominator < 4}) == 5 and 5 * 0.04 + 0.25 < 0.5, says="(a) ½, ⅓, ⅕, 0, 1, 1. (b) Seven: 0, 1, ½, ⅓, ⅔, ¼, ¾. (c) Only bottoms q < 2/ε come into question. (d) It is 0. (e) Here only finitely many jumps are higher than any given size.")
    a(13, all(close(sum(sin(k * pi / m) for k in range(1, m)), 1 / math.tan(pi / (2 * m))) for m in (2, 6, 50)) and _all([(2 / pi, "0.6366"), (pi / 6 / math.tan(pi / 12), "1.954"), (1 / pi, "0.318"), (sqrt(1000 * 2 / pi * (1 - 2 / pi)), "15"), (2000 / 637 * 15 / 637, "0.07")]) and close(_area(sin, 0, pi), 2), says="(a) See the solution. (b) Equal pieces of the angle have equal probabilities. (c) 2. (d) 2/π = 0.637. You could measure π. (e) It is halved, 1/π.")

    order = "ppnpppnnpnpnpnnnpnpn"
    columns = [order[:i].count("p") for i, k in enumerate(order) if k == "n"]
    rows = [order[i:].count("n") for i, k in enumerate(order) if k == "p"]
    a("paper, columns and layers", columns == [2, 5, 5, 6, 7, 8, 8, 8, 9, 10] and rows == [10, 10, 9, 9, 9, 7, 6, 5, 2, 1] and sum(columns) == sum(rows) == 68, says="2, 5, 5, 6, 7, 8, 8, 8, 9 and 10, together 68")
    a("paper, work it", 0.5 * 0.5 + 0.5 == 0.75 and (50 + 50 / 2) / 100 == 0.75 and 0.5 * (0.5 + 1) == 0.75 and 90 * 45 / (10 * 90) == 4.5 and 90 * 5 / 900 == 0.5, says="90 · 45/(10 · 90) = 4.5")


# ----- 10.3 the fundamental theorem of calculus -----


@page(S + "the-fundamental-theorem-of-calculus/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, atan, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.atan, math.pi
    g, A = lambda x: 30 * x - 3 * x * x, lambda x: 15 * x * x - x**3
    a("opening, Ana", rounds_to(_sums(g, 0, 12, 60)[3], "432.1") and A(12) == 432 and g(5) == 75, says="After half an hour she has 432.1 metres")
    a("step 1, the table", [g(x) for x in (0, 2, 4, 5, 8, 10, 12)] == [0, 48, 72, 75, 48, 0, -72] and [A(x) for x in (0, 2, 4, 5, 8, 10, 12)] == [0, 52, 176, 250, 448, 500, 432], says="| A(x) | 0 | 52 | 176 | 250 | 448 | 500 | 432 |")
    a("step 2, the strip", close(A(4.1), 183.229) and close((A(4.1) - A(4)) / 0.1, 72.29) and rounds_to(g(4.1), "72.57"), says="7.229 metres on 0.1 kilometres, a rate of 72.29")
    a("step 3", A(6) - A(2) == 272 and A(6) == 324, says="climbs 324 − 52 = 272 metres")
    table = [(lambda x: x**2.5, lambda x: x**3.5 / 3.5), (lambda x: 1 / x, ln), (lambda x: exp(-0.7 * x), lambda x: exp(-0.7 * x) / -0.7), (lambda x: cos(3 * x), lambda x: sin(3 * x) / 3), (lambda x: sin(3 * x), lambda x: -cos(3 * x) / 3), (lambda x: 1 / (1 + x * x), atan)]
    a("step 4, the table", all(close(_area(f, 0.5, 2.3), H(2.3) - H(0.5), 1e-5) for f, H in table), says="| 1/(1 + x²) | arctan x | all x |")
    a("step 4, open accounts", rounds_to(24 / pi, "7.64") and close(_area(lambda s: cos(pi * s / 12), -6, 6), 24 / pi, 1e-5) and close(_area(sin, 0, pi), 2, 1e-5) and close(_area(lambda x: 1 / (1 + x * x), 0, 1), pi / 4, 1e-6), says="= \\frac{24}{\\pi} = 7.64")
    a("step 5, up and down", A(10) - (A(12) - A(10)) == 568, says="and that is 568")
    K = lambda x: A(x + 1) - A(x)
    a("step 6, hardest kilometre", close(K(4.5), 74.75) and K(4.4) < K(4.5) > K(4.6) and close(g(5.5), g(4.5)), says="with a climb of 74.75 metres")

    c, Q = lambda T: 1.06 + 0.00018 * T - 15000 / T**2, lambda T: 1.06 * T + 0.00009 * T * T + 15000 / T
    H = Q(900) - Q(350)
    a("example 1, (a)", _all([(Q(900), "1043.567"), (Q(350), "424.882"), (H, "618.685"), (120 * H, "74242"), (120 * H / 3600, "20.6")]) and close(_area(c, 350, 900), H, 1e-3), says="so the heater stores 20.6 kilowatt-hours")
    a("example 1, (b)", _all([(c(350), "1.0006"), (c(900), "1.2035"), (c(350) * 550, "550.3"), ((c(350) + c(900)) * 275, "606.1"), (100 * (1 - 550.3 / 618.7), "11"), (100 * (1 - 606.1 / 618.7), "2")]), says="1.102 · 550 = 606.1")
    a("example 1, (c)", _all([(Q(625), "721.66"), (c(625), "1.134"), (12.56 / 1.134, "11.1"), (Q(636.1), "734.26"), ((Q(900) + Q(350)) / 2, "734.22")]) and abs(Q(636.07) - 734.22) < 0.02, says="The heater is half full at 636 kelvin or 363 °C")
    a("example 1, (d)", _all([(2.6 / 120 / c(350), "0.02165"), (156 / 120 / c(350), "1.30"), (156 / 120 / c(900), "1.08"), (74242 / 2.6, "28555"), (1.2035 * 550, "662")]), says="Filling takes 74,242/2.6 = 28,555 seconds")
    W = lambda x: 300 * x * x - 160 * x**3
    a("example 2", close(W(0.5), 55) and close(W(0.4), 37.76) and _all([(sqrt(3300), "57.4"), (57.4 * 3.6, "207"), (W(0.4) / W(0.5), "0.687"), (sqrt(0.687), "0.829"), (W(0.5) - W(0.49), "1.79")]) and close(180 * 0.25, 45) and close(0.75 * 55, 41.25), says="(Exactly it is 1.79.)")
    r = lambda x: 0.8 / (0.64 * cos(x) ** 2 + sin(x) ** 2)
    deg = math.degrees
    a("example 3", close(_area(r, 0, pi), pi, 1e-6) and _all([(deg(_area(r, 0, 2 * pi / 3)), "114.8"), (deg(atan(1.25 * tan(2 * pi / 3))), "-65.2"), (deg(atan(1.25)), "51.3"), (deg(math.acos(0.8)), "36.9")]) and close(r(0), 1.25) and close(r(pi / 2), 0.8) and close(1 / 0.64, 1.5625), says="From 0 to 120° it is 90° + (−65.2° − (−90°)) = 114.8°")

    a(1, close(_area(lambda x: 3 * x * x - 4 * x + 1, 0, 2), 2, 1e-5) and close(_area(lambda x: 6 / sqrt(x), 1, 4), 12, 1e-5) and close(_area(lambda x: exp(2 * x), 0, ln(3)), 4, 1e-5) and close(_area(lambda x: sin(3 * x), 0, pi / 6), 1 / 3, 1e-5) and close(_area(lambda x: 1 / x, 2, 2 * math.e), 1, 1e-5) and close(_area(lambda x: 1 / (1 + x * x), 0, sqrt(3)), pi / 3, 1e-5), says="(a) 2. (b) 12. (c) 4. (d) ⅓. (e) 1. (f) π/3.")
    slope = lambda F_, x, h=1e-4: (F_(x + h) - F_(x - h)) / (2 * h)
    a(2, close(slope(lambda x: _area(lambda t: sqrt(1 + t**3), x, 5), 2), -3, 1e-4) and close(slope(lambda x: _area(lambda t: exp(-t * t), 0, x * x), 0.9), 1.8 * exp(-(0.9**4)), 1e-4) and close(_area(lambda t: 1 / t, 1.7, 3.4), ln(2), 1e-5), says="2x·$$e^{-x^4}$$")
    pond = ((0, 0), (2, 4), (4, 0), (6, -2), (8, -2), (9, 0), (10, 2))
    run, total = [0], 0
    for (s, u), (t, v) in zip(pond, pond[1:]):
        total += (t - s) * (u + v) / 2
        run.append(total)
    a(3, run == [0, 4, 8, 6, 2, 1, 2] and min(run[2:]) + 5 == 6, says="| A | 0 | 4 | 8 | 6 | 2 | 1 | 2 |")
    a(4, close(_area(lambda x: sin(2 * x), 0, pi / 4), 0.5, 1e-5) and close(_area(abs, -3, 1), 5, 1e-3) and rounds_to(-ln(2), "-0.693") and close(_area(lambda x: (x * x + 1) ** 2, 0, 1), 28 / 15, 1e-5) and rounds_to(28 / 15, "1.867") and close((0.25 + 1) ** 2, 1.5625), says="(e) 28/15.")
    a(5, all(close(_area(cos, 0, -x), -_area(cos, 0, x), 1e-6) for x in (1, 2.5)), says="(d) False. (e) True. (f) True.")
    U = lambda t: 135 * t * t * (0.2 - t)
    a(6, close(_area(U, 0, 0.2), 0.018, 1e-6) and close(_area(lambda t: 2 * U(2 * t), 0, 0.1), 0.018, 1e-6) and rounds_to(U(54 / 405), "0.16") and close(0.018 / 0.015, 1.2) and max(U(k / 1000) for k in range(201)) <= U(54 / 405) and close(0.0006 / 6, 0.0001), says="(b) 1.2 tesla.")
    C = lambda t: 80 * exp(-0.008 * t)
    a(7, _all([(_area(C, 0, 240), "8534"), (870 / 8534, "0.1019"), (0.1019 * 10000, "1019"), (240 * C(120), "7352"), (3.625 / C(120), "0.118"), (100 * (118.3 / 101.9 - 1), "16"), (C(120), "30.6")]) and abs(0.853 * 1019 - 870) < 1, says="(c) 118 is 16 per cent too large.")
    a(8, _all([(4 * pi / 3 * 386, "1617"), (4 * pi / 3 * 343, "1437"), (386 / 7.29, "53"), (160 / (4 * pi * 49), "0.26"), (160 / (4 * pi * 81), "0.16"), (1617 / 160, "10.1"), (128 * pi * 4, "1608")]), says="0.26 and 0.16 mm a minute, 10.1 minutes")
    flow = lambda t: 900 * 3600 * sin(pi * t / 6.2)
    a(9, _all([(_area(flow, 0, 6.2) / 1e6, "12.79"), (12.79 / 5.2, "2.46"), (_area(flow, 0, 2) / 1e6, "3.01"), (301 / 12.79, "24"), (3.24 / 5.2, "0.62"), (900 * 2 / pi, "573"), (573 * 3600 * 6.2 / 1e6, "12.79"), (cos(2 * pi / 6.2), "0.5290")]), says="(d) 2/π of the top: 573.")
    sales = lambda t: 2000 if t < 0 else 1400
    M = lambda x: (2000 * max(0, 7 - x) + 1400 * min(7, x)) / 7
    a(10, close(M(3.5), 1700) and close(M(7), 1400) and close(M(9), 1400) and rounds_to(600 / 7, "86") and close((1900 - 2600) / 7, -100) and sales(-1) == 2000, says="M shows 1,700")
    a(11, close(1 + 2 * _area(lambda t: exp(2 * t), 0, 1.3), exp(2.6), 1e-4) and close(_area(lambda t: t / 2, 0, 6), 9), says="(a) 2x. (b) None. (c) $$e^{2x}$$. (d) x/2.")
    rough = lambda x: 2 * x * sin(1 / x) - cos(1 / x)
    a(12, rounds_to(2 * sin(1), "1.683") and abs(2 * _area(rough, 0.001, 1, 200000) - 2 * sin(1)) < 1e-4, says="2 sin 1 = 1.683")
    sq = lambda n: F(n * (n - 1) * (n - 2), 3) + F(n * (n - 1), 2)
    a(13, all(sum(k * k for k in range(n)) == sq(n) == F(n * (n - 1) * (2 * n - 1), 6) and sum(k * 2**k for k in range(n)) == (n - 2) * 2**n + 2 for n in range(1, 30)), says="and 2 · 16 + 2 = 34")

    relu = lambda z: max(z, 0)

    def shares(slopes, x, m, where):
        out = [0.0, 0.0]
        for k in range(m):
            al = (k + where) / m
            for i, s in enumerate(slopes(al * x[0], al * x[1])):
                out[i] += x[i] * s / m
        return out

    net = lambda u, v: relu(relu(u) - 1 - relu(v))
    ns = lambda u, v: (1, -1) if net(u, v) > 0 else (0, 0)
    s1, s2, s3 = shares(ns, (3, 1), 10000, 0.5), shares(ns, (2.5, 0.8), 20, 1), shares(ns, (2.5, 0.8), 100000, 0.5)
    a("paper, (a) and (b)", close(s1[0], 1.5, 1e-3) and close(s1[1], -0.5, 1e-3) and net(3, 1) == 1 and net(0, 0) == 0, says="So the shares are 3 · ½ = 1.5 and 1 · (−½) = −0.5.")
    a("paper, (c)", close(s2[0], 1.125) and close(s2[1], -0.36) and _all([(s3[0], "1.029"), (s3[1], "-0.329"), (net(2.5, 0.8), "0.700"), (1 / 1.7, "0.588"), (1 - 1 / 1.7, "0.4118"), (100 * (0.765 / 0.7 - 1), "9")]), says="their sum is 0.765, off by 9 per cent")
    a("paper, (d)", close(sum(F(2**k, 3 ** (k + 1)) for k in range(80)), 1), says="= \\frac{1/3}{1 - 2/3} = 1$$")
    step = lambda z: 1 if z > 0 else 0
    a("paper, (e)", shares(lambda u, v: (step(u - v), 1 - step(u - v)), (1, 1), 50, 1) != shares(lambda u, v: (1 - step(v - u), step(v - u)), (1, 1), 50, 1) and all(v + relu(u - v) == u + relu(v - u) == max(u, v) for u in range(-3, 4) for v in range(-3, 4)), says="One function, two answers.")


# ----- 10.4 antiderivatives -----


@page(S + "antiderivatives/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, atan, asin, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.atan, math.asin, math.pi
    slope = lambda G, x, h=1e-5: (G(x + h) - G(x - h)) / (2 * h)
    fits = lambda pairs, places=(0.3, 0.7, 1.1): all(abs(slope(G, x) - f(x)) < 1e-6 * (1 + abs(f(x))) for f, G in pairs for x in places)
    w = 2.5 * pi
    a("opening", _all([(1.5 / w, "0.191"), (1.5 / w**2, "0.0243"), (300 / w**2, "4.9")]) and close(0.002 * 400, 0.8), says="the position is −0.0243 cos(2.5πt)")
    a("step 3, the table", fits([(lambda x: 3**x, lambda x: 3**x / ln(3)), (lambda x: 1 / cos(x) ** 2, tan), (math.cosh, math.sinh), (math.sinh, math.cosh), (lambda x: 1 / sqrt(1 + x * x), math.asinh)]) and fits([(lambda x: 1 / x, lambda x: ln(-x))], (-0.5, -2)) and fits([(lambda x: 1 / sqrt(1 - x * x), asin)], (-0.5, 0.6)), says="| 1/√(1 + x²) | arsinh x | all x |")
    a("step 4, rewriting", all(close((x * x + 1) ** 2 / x, x**3 + 2 * x + 1 / x) and close((x + 2) / sqrt(x), x**0.5 + 2 * x**-0.5) and close(sin(x) ** 2, 0.5 - 0.5 * cos(2 * x)) and close(tan(x) ** 2, 1 / cos(x) ** 2 - 1) and close(sin(3 * x) * sin(5 * x), 0.5 * cos(2 * x) - 0.5 * cos(8 * x)) for x in (0.4, 1.2, 2.2)), says="| sin 3x · sin 5x | ½ cos 2x − ½ cos 8x |")
    a("step 5, a line inside", fits([(lambda x: exp(-0.4 * x), lambda x: -exp(-0.4 * x) / 0.4), (lambda x: cos(5 * x + 2), lambda x: sin(5 * x + 2) / 5), (lambda x: 1 / (3 * x + 2), lambda x: ln(3 * x + 2) / 3), (lambda x: 1 / (9 + x * x), lambda x: atan(x / 3) / 3)]), says="\\frac1r\\,\\arctan\\frac xr + C")
    a("step 6, repairs", fits([(lambda x: x * sqrt(x * x + 1), lambda x: (x * x + 1) ** 1.5 / 3), (ln, lambda x: x * ln(x) - x), (lambda x: x * exp(-x), lambda x: -x * exp(-x) - exp(-x)), (lambda x: exp(-x) * sin(2 * x), lambda x: exp(-x) * (-sin(2 * x) / 5 - 2 * cos(2 * x) / 5))]), says="So A = −⅕ and B = −⅖.")
    a("step 7, offset", close(0.004 * 20, 0.08) and close(0.5 * 0.004 * 400, 0.8) and rounds_to(w, "7.85"), says="½ · 0.004 · 400 = 0.8 metres")
    rough = lambda t: 1.0
    a("derivation, the rounds", rounds_to(1 + 1 + F(1, 2) + F(1, 6) + F(1, 24), "2.708") and rough(0) == 1 and all(1 + x + x * x / 2 + x**3 / 6 < exp(x) for x in (0.2, 1, 2)), says="1 + x + \\frac{x^2}{2} + \\frac{x^3}{6}")
    y = lambda x: F(3, 100) * x - F(x) ** 3 / 150 + F(x) ** 4 / 900
    a("example 1", y(3) == 0 and y(F(3, 2)) == F(28125, 1000000) and all(y(F(k, 7)) == (27 * F(k, 7) - 6 * F(k, 7) ** 3 + F(k, 7) ** 4) / 900 for k in range(20)) and F(800, 60000) == F(1, 75) and _all([(28.125 / 16, "1.8"), (math.degrees(atan(0.03)), "1.7")]), says="= 0.028125 metres, or 28 millimetres")
    s = (30 + sqrt(970.56)) / 9.8
    a("example 2", close(240 * 0.2 - 450 * 0.04, 30) and close(120 * 0.04 - 150 * 0.008, 3.6) and _all([(30 / 9.8, "3.06"), (3.6 + 900 / 19.6, "49.5"), (s, "6.24"), (s + 0.2, "6.44")]) and close(900 + 4 * 4.9 * 3.6, 970.56), says="= 6.24 seconds, 6.44 seconds after the start")
    a("example 3", _all([(27 / (2 * pi), "4.30"), (25.5 / (2 * pi), "4.06")]) and 12 * 8 - 0.75 * 64 == 48 and 9 * 4 - 0.75 * 16 == 24 and 24 + 3 - 1.5 == 25.5, says="A stronger click with 12 − 1.5t lasts 8 seconds and turns 48 radians.")

    a(1, fits([(lambda x: 4 * x**3 - 6 * x + 5, lambda x: x**4 - 3 * x * x + 5 * x), (lambda x: 3 * sqrt(x) + 2 / x**3, lambda x: 2 * x**1.5 - x**-2), (lambda x: 5 / x - 2 * exp(x), lambda x: 5 * ln(x) - 2 * exp(x)), (lambda x: 3 * cos(x) + 4 * sin(x), lambda x: 3 * sin(x) - 4 * cos(x)), (lambda x: 10**x, lambda x: 10**x / ln(10))]) and fits([(lambda x: 6 / (1 + x * x) - 1 / sqrt(1 - x * x), lambda x: 6 * atan(x) - asin(x))], (-0.5, 0.4)), says="(f) 6 arctan x − arcsin x + C")
    a(2, fits([(lambda x: (x - 2) ** 2 / x, lambda x: x * x / 2 - 4 * x + 4 * ln(x)), (lambda x: (x**3 + 1) / sqrt(x), lambda x: 2 / 7 * x**3.5 + 2 * sqrt(x)), (lambda x: (2**x + 1) ** 2, lambda x: 4**x / ln(4) + 2 * 2**x / ln(2) + x), (lambda x: cos(x) ** 2, lambda x: x / 2 + sin(2 * x) / 4), (lambda x: (x * x - 1) / (x * x + 1), lambda x: x - 2 * atan(x)), (lambda x: sin(2 * x) * cos(6 * x), lambda x: cos(4 * x) / 8 - cos(8 * x) / 16)]), says="(f) ⅛ cos 4x − (1/16) cos 8x.")
    a(3, fits([(lambda x: (3 * x - 5) ** 4, lambda x: (3 * x - 5) ** 5 / 15), (lambda x: 1 / (7 - 2 * x), lambda x: -ln(7 - 2 * x) / 2), (lambda x: sin(pi * x + 1), lambda x: -cos(pi * x + 1) / pi), (lambda x: 1 / (x * x + 25), lambda x: atan(x / 5) / 5), (lambda x: 1 / sqrt(16 - x * x), lambda x: asin(x / 4)), (lambda x: 1 / (x * x + 6 * x + 13), lambda x: atan((x + 3) / 2) / 2)]), says="(f) ½ arctan((x + 3)/2).")
    a(4, fits([(lambda x: x * exp(x * x), lambda x: exp(x * x) / 2), (lambda x: sin(x) ** 2, lambda x: x / 2 - sin(2 * x) / 4), (lambda x: x * sin(x), lambda x: sin(x) - x * cos(x)), (lambda x: 1 / (1 + 4 * x * x), lambda x: atan(2 * x) / 2), (lambda x: 1 / (1 + exp(x)), lambda x: x - ln(1 + exp(x)))]), says="(a), (c) and (e) are right.")
    a(5, 2 - 4 + 9 == 7 and close(3 * ln(math.e) - 1, 2) and 16 - 12 + 1 == 5 and fits([(lambda x: -4 * sin(2 * x), lambda x: 2 * cos(2 * x) - 2), (lambda x: 2 * cos(2 * x) - 2, lambda x: sin(2 * x) - 2 * x + 3)]), says="(d) sin 2x − 2x + 3.")
    T = ln(1.75) / 0.03
    a(6, _all([(T, "18.7"), (25 - T, "6.3"), (1e6 / 18.65 / 100, "536")]) and close(40000 / 0.03 * (exp(0.03 * T) - 1), 1e6) and close(40000 * 1.75, 70000) and rounds_to(70000 * (1 - exp(-0.03)) / 0.03 / 1000, "69"), says="(c) 70,000 t a year, and 69,000 t. (d) 6.3 years.")
    z = 3 * (exp(0.72) - 1)
    a(7, _all([(ln(2) / 0.6, "1.16"), (exp(0.72), "2.054"), (z, "3.16"), (z / 1.2, "2.64"), (1.8 + 0.6 * z, "3.70")]) and close(1.8 * 1.2, 2.16) and close(_area(lambda u: 1 / (1.8 + 0.6 * u), 0, z), 1.2, 1e-6), says="(a) 1.16 s. (b) 3.16 km. (c) 1 km too shallow.")
    k = 0.000039
    a(8, _all([(k * 78000, "3.04"), (k * 60000, "2.34"), (ln(78 / 60) / k, "6727"), (18000 / (k * 78000), "5917"), (18000 / (k * 69000), "6689"), (ln(76 / 58) / k, "6931"), (18000 / 2.34, "7692"), (100 * (1 - 5917 / 6727), "12")]) and 6931 - 6727 == 204, says="= 6,931 kilometres, 204 more")
    a(9, _all([(15 * (1.2 * 2 / pi) ** 2, "8.8"), (4 / pi**2, "0.405"), (15 * 0.25 / 2, "1.9"), (10.8 + 15 * 0.25 / 2, "12.7"), (9 * (1 / 1.4 + 1 / 3.2), "9.24")]) and close(10.8 * 3600, 38880) and close(21.6 / 2 / 1.8, 6) and abs(_area(lambda t: 18 * sin(0.9 * t) * sin(2.3 * t), 0, 500, 20000)) < 9.3, says="In both cases somebody has taken a mean first and squared then.")
    a(10, all(rounds_to(1000 * A_ / (2 * pi * f_), "6.4") for f_, A_ in ((5, 0.2), (50, 2), (500, 20))) and _all([(1000 * 0.2 / (10 * pi) ** 2, "0.20"), (2000 / (100 * pi) ** 2, "0.020"), (20000 / (1000 * pi) ** 2, "0.0020")]), says="| bearing | 6.4 mm/s | 0.0020 mm |")
    a(11, all(close(sin(x) ** 2 + cos(x) ** 2, 1) and close(sin(x) ** 2 - 0.5, -0.5 * cos(2 * x)) and close(atan(x) + atan(1 / x), math.copysign(pi / 2, x)) and close(0.5 * ln(4 * x * x + 4), 0.5 * ln(x * x + 1) + ln(2)) for x in (-2, -0.3, 0.7, 5)), says="(d) Both, the difference is ln 2.")
    low = 0.2 - 0.02 + 0.008 / 3 - 0.0004
    a(12, all(close(1 / (1 + t), 1 - t + t * t - t**3 + t**4 / (1 + t)) for t in (0.1, 1, 3)) and 0.18226 < low < ln(1.2) < low + 0.000064 < 0.18234 and rounds_to(low, "0.1822667") and close(ln(4 / 3) + ln(1.5), ln(2)), says="(c) 0.18226 < ln 1.2 < 0.18234.")
    a(13, fits([(lambda x: x * exp(-x * x), lambda x: -exp(-x * x) / 2), (lambda x: x**3 * exp(-x * x), lambda x: -(x * x + 1) / 2 * exp(-x * x)), (lambda x: (x * x - 0.5) * exp(-x * x), lambda x: -x / 2 * exp(-x * x))]), says="(d) For odd n only.")

    v0, af, t1, tf = 45.95, -1.305, 20.65, 90
    a("paper, (a) and (f)", close(0.5 * 1.3 * 2500, 1625) and _all([(1 / 981, "0.00102"), (math.degrees(1 / 981), "0.06")]) and close(0.5 * 2500, 1250), says="½ · 1.3 · 2,500 = 1,625")
    corr = lambda t2, D=-1924.4: D - ((v0 + af * t2) * (t2 - t1) / 2 + (v0 + af * t2) * (tf - t2) + af * (tf - t2) ** 2 / 2)
    a("paper, (d)", close(corr(40) - corr(30), 5 * (v0 + af * t1), 1e-6) and close(corr(80) - corr(70), 5 * (v0 + af * t1), 1e-6), says="with the slope $$\\tfrac12(v_0 + a_f t_1) = \\tfrac12 v_f(t_1)$$")
    a("paper, (e)", _all([(541 / 56.93, "9.50"), (118 / 9.5, "12.4"), (33.07 - 12.42, "20.65"), (19 + 1.305 * 20.65, "45.95"), (45.95 - 1.305 * 90, "-71.5")]), says="45.95 − 117.45 = −71.5 cm/s")


# ----- 10.5 substitution -----


@page(S + "substitution/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, atan, asin, tanh, cosh, atanh, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.atan, math.asin, math.tanh, math.cosh, math.atanh, math.pi
    slope = lambda G, x, h=1e-5: (G(x + h) - G(x - h)) / (2 * h)
    fits = lambda pairs, places=(0.3, 0.7, 1.1): all(abs(slope(G, x) - f(x)) < 1e-5 * (1 + abs(f(x))) for f, G in pairs for x in places)
    dust = lambda z: 100 / (1 - z / 2000)
    a("opening and step 1", all(rounds_to(dust(z), s) for z, s in ((0, "100"), (400, "125"), (800, "167"), (1200, "250"), (1600, "500"))) and close(dust(800) * 0.12, 20) and close(dust(1600) * 0.04, 20) and _all([(10000 * ln(5), "16094"), (_area(dust, 0, 1600) / 1000, "322")]), says="10{,}000\\,\\ln 5 = 16{,}094")
    a("step 2 and 3", fits([(lambda x: 2 * x * cos(x * x), lambda x: sin(x * x)), (lambda x: x * exp(-x * x / 2), lambda x: -exp(-x * x / 2)), (lambda x: x / (1 + x * x), lambda x: 0.5 * ln(1 + x * x)), (lambda x: ln(x) / x, lambda x: ln(x) ** 2 / 2), (lambda x: cos(x) ** 3 * sin(x), lambda x: -cos(x) ** 4 / 4), (lambda x: exp(x) / (1 + exp(x)), lambda x: ln(1 + exp(x))), (lambda x: exp(1 / x) / x**2, lambda x: -exp(1 / x)), (tan, lambda x: -ln(abs(cos(x))))]), says="| $$e^{1/x}$$/x² | 1/x | −dx/x² | −eᵘ |")
    a("step 4", rounds_to(0.5 * ln(5), "0.805") and close(_area(lambda x: x / (1 + x * x), 0, 2), 0.5 * ln(5), 1e-6) and close(_area(lambda x: sin(x) / (1 + cos(x) ** 2), 0, pi / 2), pi / 4, 1e-6), says="\\frac12\\ln 5 = 0.805")
    a("step 5", fits([(lambda x: x * sqrt(x + 1), lambda x: 0.4 * (x + 1) ** 2.5 - 2 / 3 * (x + 1) ** 1.5), (lambda x: 1 / (1 + sqrt(x)), lambda x: 2 * sqrt(x) - 2 * ln(1 + sqrt(x)))]), says="2\\sqrt x - 2\\ln(1 + \\sqrt x) + C")
    a("step 6 and 7", close(_area(lambda x: x * exp(x * x), -1, 1), 0, 1e-9) and close(_area(lambda x: 1 / x, 1, 3), _area(lambda x: 1 / x, 10, 30), 1e-6) and close(_area(lambda x: sin(x) ** 2, 0, pi / 2), pi / 4, 1e-9), says="From 1 to 3 there is as much area as from 10 to 30 or from 0.1 to 0.3.")
    area = pi * 0.25**2
    a("example 1", F(7, 8) - F(7, 15) == F(49, 120) and close(24 * 49 / 120, 9.8) and _all([(area, "0.196"), (12 * area, "2.36"), (12 * area * 3600, "8482"), (9.8 * area, "1.924"), (9.8 * area * 3600, "6927"), ((49 / 60) ** 7, "0.242"), (49 / 60, "0.82")]), says="So Q = 1.924 cubic metres a second".replace("So Q", "so Q"))
    c = sqrt(2.5 / 0.0015)
    still = ln(2.5 / 1.15) / 0.003
    wind = ln(2.4625 / 1.15) / 0.003 - 5 / (0.0015 * c) * (atanh(30 / c) - atanh(5 / c))
    a("example 2", _all([(still, "259"), (ln(2.4625 / 1.15) / 0.003, "253.8"), (5 / (0.0015 * c), "81.65"), (atanh(30 / c), "0.9392"), (atanh(5 / c), "0.1231"), (wind, "187"), (c, "40.825")]) and close(_area(lambda v: v / (2.5 - 0.0015 * v * v), 0, 30), still, 1e-5) and close(_area(lambda u: (u - 5) / (2.5 - 0.0015 * u * u), 5, 30), wind, 1e-5) and 1.35 / 2.5 > 0.5, says="= 333.3 \\cdot 0.7765 = 259")
    x3 = 3.0
    steps = []
    for _k in range(60):
        x3 = 3 * (1 - exp(-x3))
        steps.append(x3)
    planck = lambda x: x**3 / (exp(x) - 1)
    total = pi**4 / 15
    a("example 3", all(rounds_to(v, s) for v, s in zip(steps, ("2.851", "2.827", "2.822"))) and _all([(steps[-1], "2.821"), (2493 / 4.965, "502"), (2493 / 2.821, "884"), (299792 / 884, "339"), (299792 / 502, "597"), (299792 / 500**2, "1.20"), (299792 / 884**2, "0.38"), (_area(planck, 2492.68 / 700, 2492.68 / 400) / total, "0.37"), (_area(planck, 1e-6, 2492.68 / 712) / total, "0.50"), (2492.68 / 3.920690, "636")]) and close(3.920690, 4 * (1 - exp(-3.920690)), 1e-5), says="start with 3 and repeat: 2.851, 2.827, 2.822, 2.821")

    a(1, fits([(lambda x: 2 * x * (x * x + 5) ** 7, lambda x: (x * x + 5) ** 8 / 8), (lambda x: x * x * exp(x**3), lambda x: exp(x**3) / 3), (lambda x: cos(x) ** 3 * sin(x), lambda x: -cos(x) ** 4 / 4), (lambda x: ln(x) ** 2 / x, lambda x: ln(x) ** 3 / 3), (lambda x: exp(sqrt(x)) / sqrt(x), lambda x: 2 * exp(sqrt(x))), (lambda x: exp(x) / (1 + exp(2 * x)), lambda x: atan(exp(x)))]), says="(f) arctan(eˣ).")
    a(2, fits([(lambda x: x / (x * x + 4), lambda x: 0.5 * ln(x * x + 4)), (lambda x: sin(x) / cos(x) ** 2, lambda x: 1 / cos(x)), (lambda x: (x + 1) * sqrt(x * x + 2 * x + 6), lambda x: (x * x + 2 * x + 6) ** 1.5 / 3), (tanh, lambda x: ln(cosh(x))), (lambda x: 1 / (x * ln(x)), lambda x: ln(abs(ln(x))))]) and fits([(lambda x: x / sqrt(1 - x**4), lambda x: asin(x * x) / 2)], (0.3, 0.7)), says="(f) ½ arcsin(x²).")
    a(3, _all([(1 - exp(-2), "0.865"), (ln(20) ** 2 / 2, "4.487")]) and close(_area(lambda x: x * exp(-x * x / 2), 0, 2), 1 - exp(-2), 1e-6) and close(_area(lambda x: sin(x) / cos(x) ** 3, 0, pi / 3), 1.5, 1e-5) and close(_area(lambda x: x**3 / sqrt(x * x + 1), 0, sqrt(3)), 4 / 3, 1e-6), says="(a) 0.865. (b) 4.487. (c) 1.5. (d) 4/3.")
    a(4, fits([(lambda x: x * sqrt(x + 4), lambda x: 0.4 * (x + 4) ** 2.5 - 8 / 3 * (x + 4) ** 1.5), (lambda x: x * (x - 3) ** 9, lambda x: (x - 3) ** 11 / 11 + 3 * (x - 3) ** 10 / 10), (lambda x: 1 / sqrt(exp(x) - 1), lambda x: 2 * atan(sqrt(exp(x) - 1)))]) and rounds_to(6 - 2 * ln(4), "3.227"), says="(c) 3.227.")
    a(5, close(_area(lambda x: x * exp(x * x), 0, 1), (exp(1) - 1) / 2, 1e-6) and close(_area(lambda x: x / sqrt(x * x + 16), 0, 3), 1, 1e-6) and close(_area(lambda x: cos(x) ** 2 * sin(x), 0, pi), 2 / 3, 1e-6) and close(_area(lambda x: cos(x) ** 2, 0, pi), pi / 2, 1e-9) and not close(slope(lambda x: (1 + x * x) ** 1.5 / (3 * x), 1), sqrt(2), 1e-3), says="(a) and (c) are right.")
    light = lambda r: 0.4 + 0.6 * sqrt(1 - r * r)
    a(6, close(_area(lambda r: light(r) * 2 * r, 0, 1), 0.8, 1e-5) and _all([(light(0.9), "0.6615"), (light(0.9) / 0.8, "0.83"), (1 / 0.8, "1.25"), (sqrt(0.0125), "0.112"), (sqrt(5 / 9), "0.745")]) and close(light(sqrt(5) / 3), 0.8), says="(a) 0.8. (b) 1.25 and 0.83 per cent.")
    a(7, _all([(100000 / 9.81, "10194"), (1200 / 9.81, "122.3"), (1200 / 9.81 / 4, "30.6"), (1 - 0.8**4, "0.59")]), says="(c) 30.6 mm. (d) 59 per cent.")
    a(8, _all([(8000 * pi, "25133"), (sqrt(200 * ln(2)), "11.8"), (800 * pi * exp(-0.5), "1524"), (exp(-0.72), "0.487")]) and close(_area(lambda r: 80 * pi * r * exp(-r * r / 200), 0, 100), 8000 * pi, 1e-5), says="(b) 11.8 m.")
    end = 40 * (1 - exp(-0.6))
    a(9, _all([(end, "18.048"), (3 * end + 0.05 * end**2, "70.43"), ((3 * end + 0.05 * end**2) * 24 / end, "93.7"), (-40 * ln(0.625), "18.8"), (15 * 24 / end, "19.9")]) and close(_area(lambda t: 3 + 0.1 * 40 * (1 - exp(-t / 40)), 0, 24), 95.8099, 1e-4), says="(b) 95.8 m³. (c) 93.7 m³.")
    a(10, _all([(sqrt(4450), "66.7"), (F(2, 3900) * 129000, "66.2"), (_area(lambda x: sqrt(6400 - 32.5 * x), 0, 120) / 120, "66.2")]) and 6400 - 32.5 * 120 == 2500, says="(b) 66.2 bar.")
    a(11, close(_area(lambda x: x * sin(x) / (1 + cos(x) ** 2), 0, pi), pi**2 / 4, 1e-5) and close(_area(lambda x: x * x / (1 + exp(x)), -2, 2), 8 / 3, 1e-5) and close(_area(lambda x: sin(x) ** 5 / (sin(x) ** 5 + cos(x) ** 5), 0, pi / 2), pi / 4, 1e-6) and close(_area(lambda x: cos(x) / (1 + exp(x)), -1, 1), sin(1), 1e-6), says="(a) π/4. (b) π²/4. (c) 8/3.")
    a(12, F(1, 18) * 8 + F(5, 9) == 1 and _all([(1 / ln(10), "0.4343"), (math.log10(2), "0.301"), (math.log10(1.5), "0.176"), (math.log10(10 / 9), "0.046")]), says="(d) 30.1, 17.6 and 4.6 per cent.")
    a(13, close(_area(lambda x: 1 / (1 + x * x), -1, 1), pi / 2, 1e-6) and abs(_area(lambda x: ln(x) / (1 + x * x), 1 / 3, 3, 20000)) < 1e-6 and all(close(_area(lambda x, n=n: 1 / ((1 + x * x) * (1 + x**n)), 1 / sqrt(3), sqrt(3)), pi / 12, 1e-5) for n in (0, 1, 2, 7, 30)), says="(c) 0. (d) π/12.")

    bell = lambda z: exp(-z * z / 2) / sqrt(2 * pi)
    new = lambda z, u: bell(z) / (1 + u / cosh(z) ** 2)
    a("paper, (b)", _all([(1 + 2 * tanh(1), "2.523"), (2 + 2 * tanh(2), "3.928"), (1 + 2 / cosh(1) ** 2, "1.840"), (1 + 2 / cosh(2) ** 2, "1.141"), (new(0, 2), "0.133"), (new(1, 2), "0.132"), (new(2, 2), "0.047"), (bell(2.523), "0.017")]), says="| 1 | 2.523 | 1.840 | 0.242 | 0.132 |")
    best = max((k / 1000 for k in range(3000)), key=lambda z: new(z, 2))
    a("paper, (c)", _all([(best + 2 * tanh(best), "1.8"), (new(best, 2), "0.138")]) and new(0.05, 0.9) < new(0, 0.9) and new(0.05, 1.1) > new(0, 1.1), says="two low hills at z′ = ±1.8 with the height 0.138")
    r3 = 2.985
    a("paper, (d)", abs(r3 - 3 * tanh(r3)) < 0.001 and _all([(math.acosh(sqrt(3)), "1.146"), (bell(0) / 2, "0.199"), (bell(r3) / (1 - 3 / cosh(r3) ** 2), "0.0048"), (bell(0) / 2 + 2 * 0.00478, "0.209")]), says="0.199 + 0.0048 + 0.0048 = 0.209")
    a("paper, (e)", _all([(-1 + ln(2), "-0.307"), (bell(0) / ln(2), "0.576"), (ln(math.e - 1), "0.541")]), says="so u = ln(e − 1) = 0.541")


# ----- 10.6 integration by parts -----


@page(S + "integration-by-parts/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, atan, asin, tanh, cosh, sinh, pi = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.atan, math.asin, math.tanh, math.cosh, math.sinh, math.pi
    slope = lambda G, x, h=1e-5: (G(x + h) - G(x - h)) / (2 * h)
    fits = lambda pairs, places=(0.3, 0.7, 1.1): all(abs(slope(G, x) - f(x)) < 1e-5 * (1 + abs(f(x))) for f, G in pairs for x in places)
    nights = 1200 * (1 - exp(-2.5))
    stay = nights - 3000 * exp(-2.5)
    a("opening and step 1", _all([(nights, "1101.5"), (100 * exp(-2.5), "8.2"), (3000 * exp(-2.5), "246.3"), (stay, "855.2"), (100 - 100 * exp(-2.5), "91.8"), (stay / (100 - 100 * exp(-2.5)), "9.3"), (30 / (exp(2.5) - 1), "2.68")]) and close(_area(lambda t: t * 100 / 12 * exp(-t / 12), 0, 30), stay, 1e-5), says="1{,}101.5 - 246.3 = 855.2")
    a("steps 2 to 4", fits([(lambda x: x * cos(x), lambda x: x * sin(x) + cos(x)), (ln, lambda x: x * ln(x) - x), (atan, lambda x: x * atan(x) - 0.5 * ln(1 + x * x)), (lambda x: x * x * exp(-x), lambda x: -(x * x + 2 * x + 2) * exp(-x))]), says="-(x^2 + 2x + 2)\\,e^{-x} + C")
    a("steps 5 and 6", fits([(lambda x: exp(-x) * sin(2 * x), lambda x: -exp(-x) * (sin(2 * x) + 2 * cos(2 * x)) / 5), (lambda x: x * atan(x), lambda x: (x * x + 1) / 2 * atan(x) - x / 2)]), says="-\\tfrac15\\,e^{-t}\\,(\\sin 2t + 2\\cos 2t) + C")
    a("derivation, the waiting room", 10 + 7 + 4 == 3 * 1 + 3 * 2 + 1 * 3 + 3 * 3 == 21, says="By hours: 10 + 7 + 4 = 21.")

    def tri(t):
        return 4 * t if t < 0.25 else 2 - 4 * t if t < 0.75 else 4 * t - 4

    tone = lambda f, k: 2 * _area(lambda t: f(t) * sin(2 * pi * k * t), 0, 1, 4000)
    a("example 1", all(close(tone(lambda t: 1 - 2 * t, k), 2 / (pi * k), 1e-4) for k in range(1, 6)) and all(abs(tone(tri, k) - s * 8 / (pi * k) ** 2) < 1e-5 for k, s in ((1, 1), (2, 0), (3, -1), (4, 0), (5, 1))) and _all([(2 / pi, "0.637"), (1 / pi, "0.318"), (2 / pi / 3, "0.212"), (0.5 / pi, "0.159"), (0.4 / pi, "0.127"), (8 / pi**2, "0.811"), (8 / pi**2 / 9, "0.090"), (8 / pi**2 / 25, "0.032")]), says="| triangle | 0.811 | 0 | −0.090 | 0 | 0.032 |")
    a("example 2", _all([(_area(lambda t: (40 + 3 * t) * exp(-0.04 * t), 0, 15), "679.8"), (2125 * exp(-0.6), "1166.2"), (1875 * (1 - exp(-0.6)), "846.0")]) and 62.5 * 15 == 937.5, says="1{,}000 - 1{,}166.2 + 846.0 = 679.8")
    a("example 3", 0.5 * (900 * 4 - 25 * 8 + 300 * 6) == 2600 and 300 * 5 + 25 * 0.5 * 8 == 1600 and (800 - 300) * 2 == 1000, says="500 · 2 = 1,000")

    a(1, fits([(lambda x: x * cos(3 * x), lambda x: x * sin(3 * x) / 3 + cos(3 * x) / 9), (lambda x: x * exp(-2 * x), lambda x: -x * exp(-2 * x) / 2 - exp(-2 * x) / 4), (lambda x: x * ln(x), lambda x: x * x * ln(x) / 2 - x * x / 4), (lambda x: (2 * x + 1) * sin(x), lambda x: -(2 * x + 1) * cos(x) + 2 * sin(x)), (lambda x: x / cos(x) ** 2, lambda x: x * tan(x) + ln(abs(cos(x)))), (lambda x: x * sinh(x), lambda x: x * cosh(x) - sinh(x))]), says="(f) x cosh x − sinh x.")
    a(2, fits([(lambda x: sqrt(x) * ln(x), lambda x: 2 / 3 * x**1.5 * ln(x) - 4 / 9 * x**1.5), (lambda x: ln(x) ** 2, lambda x: x * ln(x) ** 2 - 2 * x * ln(x) + 2 * x), (lambda x: x * x * sin(x), lambda x: -x * x * cos(x) + 2 * x * sin(x) + 2 * cos(x)), (lambda x: exp(2 * x) * cos(x), lambda x: exp(2 * x) * (2 * cos(x) + sin(x)) / 5)]) and fits([(asin, lambda x: x * asin(x) + sqrt(1 - x * x))], (-0.4, 0.3, 0.8)), says="(e) ⅕ $$e^{2x}$$ (2 cos x + sin x).")
    a(3, _all([(1 - 2 / math.e, "0.264"), (pi / 2 - 1, "0.571"), (pi / 4 - ln(2) / 2, "0.439")]) and close(_area(lambda x: x * exp(-x), 0, 1), 1 - 2 / math.e, 1e-6) and close(_area(lambda x: x * cos(x), 0, pi / 2), pi / 2 - 1, 1e-5) and close(_area(atan, 0, 1), pi / 4 - ln(2) / 2, 1e-6), says="(c) 0.439. (d) π/2 − 1 = 0.571.")
    a(4, fits([(lambda x: ln(x) / x**2, lambda x: -(ln(x) + 1) / x), (lambda x: ln(x) / x, lambda x: ln(x) ** 2 / 2), (lambda x: x**3 * cos(x * x), lambda x: (x * x * sin(x * x) + cos(x * x)) / 2), (lambda x: exp(sqrt(x)), lambda x: 2 * (sqrt(x) - 1) * exp(sqrt(x))), (lambda x: x / sqrt(x + 1), lambda x: 2 / 3 * (x - 2) * sqrt(x + 1))]), says="(e) ⅔ (x − 2) √(x + 1).")
    a(5, close(_area(lambda x: x * sin(x), 0, pi), pi, 1e-5) and close(_area(lambda x: ln(1 + x), 0, 1), 2 * ln(2) - 1, 1e-6) and 2 * 4 - 4 + 0 == 4 and 8 - 5 + 1 == 4, says="(e) + f(0) is missing.")
    up = lambda t: 50 + t * (24 - t) / 6
    a(6, 98 * 192 == 18816 and 8 * (1200 + 576) == 14208 and 8 * 576 == 4608 and close(8 * _area(up, 0, 24), 12672, 1e-5) and 50 * 192 - 12672 == -3072 and F(24**3, 36) == 384, says="(c) −3,072. (d) + 3,072.")
    a(7, close(0.0005 * 864000, 432) and _all([(432 * 95 * 86400 / 1e9, "3.55"), (432 * 5 * 86400 / 1e8, "1.87"), (432 * 90 * 86400 / 1e9, "3.36")]), says="(b) 3.55 million km and 187,000 km. (c) 3.36 million km.")
    k = 3 * ln(10)
    centre = lambda T: 1 / k - T / (exp(k * T) - 1)
    a(8, _all([(k, "6.91"), (1000 / k, "145"), (1000 * centre(0.25), "91"), (exp(0.25 * k) - 1, "4.62"), (0.9 / (exp(0.9 * k) - 1), "0.0018"), (1 / (exp(k) - 1), "0.0010")]) and close(_area(lambda t: t * exp(-k * t), 0, 0.25) / _area(lambda t: exp(-k * t), 0, 0.25), centre(0.25), 1e-5), says="(c) The cut-off, 91 ms. (d) About 1 s.")
    q = lambda w: 400 * (1 - w / 40) ** 2
    a(9, close(q(8), 256) and _all([(_area(q, 8, 40), "2731"), (_area(q, 12, 40), "1829")]) and close(q(12) * 12, 2352) and close(_area(lambda w: (w - 8) * 20 * (1 - w / 40), 8, 40), _area(q, 8, 40), 1e-5), says="(c) 2,731 euros.")
    top = 0.3989 * exp(-8) / 4
    a(10, _all([(top * 1e5, "3.345"), (top * 15 / 16 * 1e5, "3.136"), (0.3989 * exp(-0.5), "0.242"), (math.erfc(1 / sqrt(2)) / 2, "0.159"), (2 / math.erfc(4 / sqrt(2)), "31574")]) and top * 15 / 16 < math.erfc(4 / sqrt(2)) / 2 < top and 31800 < 1 / (top * 15 / 16) < 31900 and 29850 < 1 / top < 29900, says="(d) Between 0 and 0.242, useless.")
    seen = [0.6321]
    for n in range(1, 9):
        seen.append(round(1 - n * seen[-1], 4))
    low = {12: 0.0}
    for n in range(12, 8, -1):
        low[n - 1] = (1 - low[n]) / n
    a(11, seen == [0.6321, 0.3679, 0.2642, 0.2074, 0.1704, 0.1480, 0.1120, 0.2160, -0.7280] and _all([(low[8], "0.1009"), (_area(lambda x: x**8 * exp(x - 1), 0, 1), "0.1009"), ((1 - 1 / math.e - 0.6321) * math.factorial(8), "0.83")]), says="(b) E₈ = −0.728, impossible.")
    bell = lambda z: exp(-z * z / 2) / sqrt(2 * pi)
    m = _area(lambda z: tanh(z) ** 2 * bell(z), -9, 9)
    a(12, rounds_to(m, "0.394") and close(_area(lambda z: (z + 2 * tanh(z)) ** 2 * bell(z), -9, 9), 5, 1e-6) and close(_area(lambda z: z**6 * bell(z), -12, 12), 15, 1e-6) and close(_area(lambda z: z**4 * bell(z), -12, 12), 3, 1e-6) and rounds_to(3 - m, "2.606"), says="(b) 1, 3, 15. (c) 5. (d) u = 0 and u = 2.")
    rest = -_area(lambda x: (1.2 - x) / x**2, 1, 1.2)
    a(13, close(0.2 + rest, ln(1.2), 1e-6) and 0.18 < ln(1.2) < 0.2 - 0.02 / 1.44 < 0.18612 and rounds_to(0.02 / 1.44, "0.0139"), says="(c) 0.1800 < ln 1.2 < 0.1861.")

    data = [1.2, -0.4, 0.5, -1.6, 0.3]
    m2, m6 = (sum(x**p for x in data) / 5 for p in (2, 6))
    a("paper, (c)", _all([(m2, "0.9"), (m6, "3.957"), (0.75 * m2 / m6, "0.171"), (5 * m6, "19.784"), (1.6**6, "16.777"), (1.2**6, "2.986")]), says="So a = 0.75 · 0.9/3.957 = 0.171.")
    a("paper, (e)", all((r * r / 2 - r * 0.4) >= 0.4**2 / 2 - 0.16 - 1e-12 for r in (0, 0.2, 0.3, 0.4, 0.5, 0.6)), says="the best value is λ = p(0)")


# ----- 10.7 trigonometric integrals and substitutions -----


@page(S + "trigonometric-integrals-and-substitutions/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, atan, asin, acos, pi, rad, deg = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.atan, math.asin, math.acos, math.pi, math.radians, math.degrees
    slope = lambda G, x, h=1e-5: (G(x + h) - G(x - h)) / (2 * h)
    fits = lambda pairs, places=(0.3, 0.7, 1.1): all(abs(slope(G, x) - f(x)) < 1e-5 * (1 + abs(f(x))) for f, G in pairs for x in places)
    cap = lambda m: 2 / pi * (acos(1 - m) - (1 - m) * sqrt(1 - (1 - m) ** 2))
    piece = _area(lambda x: sqrt(1 - x * x), 0.5, 1, 40000)
    a("opening and steps 1 to 3", abs(piece - 0.30709) < 1e-5 and _all([(4 * 0.307092, "1.228"), (cap(0.5) * 100, "39.1"), (40 * (1 - cap(0.5)), "24.4"), (cap(0.25) * 100, "14"), (cap(0.75) * 100, "69"), (cap(0.9) * 100, "87"), (325 / sqrt(2), "230")]) and close(4 * piece / pi, cap(0.5), 1e-4), says="1.228/3.1416 = 39.1 per cent")
    a("step 3, the general formula", fits([(lambda x: sqrt(9 - x * x), lambda x: 4.5 * asin(x / 3) + x / 2 * sqrt(9 - x * x)), (lambda x: cos(x) ** 3, lambda x: sin(x) - sin(x) ** 3 / 3), (lambda x: cos(x) ** 4, lambda x: 3 * x / 8 + sin(2 * x) / 4 + sin(4 * x) / 32)]), says="\\tfrac38 + \\tfrac12\\cos 2\\theta + \\tfrac18\\cos 4\\theta")
    a("steps 6 and 7", fits([(lambda x: 1 / (x * x * sqrt(4 - x * x)), lambda x: -sqrt(4 - x * x) / (4 * x)), (lambda x: 1 / cos(x), lambda x: ln(1 / cos(x) + tan(x))), (lambda x: sqrt(1 + x * x), lambda x: (x * sqrt(1 + x * x) + ln(x + sqrt(1 + x * x))) / 2)]), says="-\\frac{\\sqrt{4 - x^2}}{4x} + C")
    a("steps 8 and 9", rounds_to(atan(0.5) / 2, "0.232") and close(_area(lambda t: 1 / (5 + 3 * cos(t)), 0, pi / 2), atan(0.5) / 2, 1e-6) and _all([(pi / 16, "0.196"), (pi / 10, "0.314")]) and fits([(lambda x: x * sqrt(1 - x * x), lambda x: -((1 - x * x) ** 1.5) / 3)], (0.2, 0.5, 0.8)) and all(close(5 + 4 * x - x * x, 9 - (x - 2) ** 2) for x in (0.0, 1.5, 4.0)), says="the value is ½ arctan ½ = 0.232")
    rise = lambda d: ln(1 / cos(rad(d)) + tan(rad(d)))
    a("example 1", _all([(100 / (2 * pi), "15.92"), (rise(30), "0.5493"), (rise(60), "1.3170"), (rise(80), "2.4362"), (rise(30) * 15.92, "8.7"), (rise(60) * 15.92, "21.0"), (rise(80) * 15.92, "38.8"), (exp(pi), "23.14"), ((exp(pi) - exp(-pi)) / 2, "11.55"), (deg(atan((exp(pi) - exp(-pi)) / 2)), "85.05"), (0.17453 * sum(1 / cos(rad(5 + 10 * k)) for k in range(6)), "1.3126")]), says="So tan φ = ½(S − 1/S) = 11.55, and φ = 85.05°.")
    s = 12 / 7
    pole = 2.8 / (2 * s) * (s * sqrt(1 + s * s) + ln(s + sqrt(1 + s * s)))
    a("example 2", _all([(pole, "3.85"), (sqrt(1 + s * s), "1.9846"), (s * sqrt(1 + s * s), "3.4022"), (ln(3.6989), "1.3080"), (2 * math.hypot(1.4, 1.2), "3.69"), (2.8 * (1 + 8 / 3 * (1.2 / 2.8) ** 2), "4.17")]) and close(2 * _area(lambda x: sqrt(1 + (s * x / 1.4) ** 2), 0, 1.4), pole, 1e-6) and 1.015 / (0.5 * (sqrt(1.09) + math.asinh(0.3) / 0.3)) - 1 < 0.001, says="L = 3.85 metres.")
    turn = _area(lambda t: 1 / (2 + cos(t)), 0, 2 * pi)
    a("example 3", close(turn, 2 * pi / sqrt(3), 1e-9) and _all([(turn, "3.63"), (24 * turn, "87"), (2 * pi / 3, "2.09"), (2 * pi, "6.28"), (2 * pi * F(7, 12), "3.67"), (2 * pi / turn, "1.73")]), says="24 turns take 87 seconds.")

    a(1, fits([(lambda x: sin(3 * x) ** 2, lambda x: x / 2 - sin(6 * x) / 12), (lambda x: sin(x) ** 3, lambda x: -cos(x) + cos(x) ** 3 / 3), (lambda x: sin(x) ** 2 * cos(x) ** 3, lambda x: sin(x) ** 3 / 3 - sin(x) ** 5 / 5), (lambda x: (sin(x) * cos(x)) ** 2, lambda x: x / 8 - sin(4 * x) / 32), (lambda x: tan(x) ** 2, lambda x: tan(x) - x), (lambda x: cos(5 * x) * cos(2 * x), lambda x: sin(3 * x) / 6 + sin(7 * x) / 14)]), says="(d) x/8 − (sin 4x)/32.")
    a(2, fits([(lambda x: 1 / sqrt(16 - x * x), lambda x: asin(x / 4)), (lambda x: sqrt(9 - x * x), lambda x: 4.5 * asin(x / 3) + x * sqrt(9 - x * x) / 2), (lambda x: (x * x + 4) ** -1.5, lambda x: x / (4 * sqrt(x * x + 4))), (lambda x: 1 / sqrt(x * x + 9), lambda x: ln(x + sqrt(x * x + 9)))]) and fits([(lambda x: 1 / (x * x * sqrt(x * x - 1)), lambda x: sqrt(x * x - 1) / x)], (1.3, 2.0, 5.0)), says="(e) √(x² − 1)/x.")
    a(3, _all([(pi / 2, "1.571"), (pi / 8 + 0.25, "0.643"), (3 * pi / 16, "0.589")]) and close(_area(lambda x: 1 / (1 + x * x) ** 2, 0, 1), pi / 8 + 0.25, 1e-6) and close(_area(lambda x: cos(x) ** 4, 0, pi / 2), 3 * pi / 16, 1e-6) and abs(_area(lambda x: sin(3 * x) * sin(5 * x), 0, 2 * pi)) < 1e-9, says="(c) 0.643. (d) 0.589. (e) 0 and π.")
    a(4, fits([(lambda x: x**3 * sqrt(1 - x * x), lambda x: -((1 - x * x) ** 1.5) / 3 + (1 - x * x) ** 2.5 / 5)], (0.2, 0.5, 0.8)) and fits([(lambda x: 1 / sqrt(6 * x - x * x), lambda x: asin((x - 3) / 3)), (lambda x: 1 / (x * x + 4 * x + 13), lambda x: atan((x + 2) / 3) / 3), (lambda x: cos(x) / (1 + sin(x) ** 2), lambda x: atan(sin(x)))]) and fits([(lambda x: sqrt(x * x - 25) / x, lambda x: sqrt(x * x - 25) - 5 * acos(5 / x))], (6.0, 9.0, 20.0)), says="(e) √(x² − 25) − 5 arccos(5/x).")
    a(5, close(_area(lambda x: abs(sin(x)), 0, 2 * pi), 4, 1e-5) and rounds_to(ln(1 + sqrt(2)), "0.881") and close(_area(lambda x: 1 / sqrt(4 + x * x), 0, 2), ln(1 + sqrt(2)), 1e-6) and fits([(lambda x: sin(x) ** 2, lambda x: (x - sin(x) * cos(x)) / 2)]) and fits([(lambda x: 1 / sqrt(x * x - 1), lambda x: ln(x + sqrt(x * x - 1)))], (1.5, 3.0)), says="(a) 4. (b) 0.881.")
    force = 9810 * 4 * pi * 0.09
    moment = _area(lambda y: 9810 * (4 - y) * (0.3 - y) * 2 * sqrt(max(0, 0.09 - y * y)), -0.3, 0.3, 40000)
    a(6, _all([(force, "11095"), (moment, "3391"), (moment / 0.6, "5651"), (force / 2, "5547"), (pi * 0.3**4 / 4, "0.006362"), (0.09 / 16 * 1000, "5.6")]) and close(moment / 0.6 / (force / 2), 1 + 0.3 / 16, 1e-4), says="(b) 11,095 newtons.")
    glow = lambda L, h, J=150: _area(lambda x: J * h / (x * x + h * h) ** 1.5, -L, L)
    a(7, rounds_to(glow(0.3, 0.5), "309") and _all([(0.3 / sqrt(0.34), "0.5145"), (0.9 / sqrt(0.19), "2.065"), (2.065 * 0.5, "1.03")]) and close(150 * 0.6 / 0.25, 360) and close(glow(0.3, 0.5), 600 * 0.3 / sqrt(0.34), 1e-6), says="(c) 309 and 600 lux.")
    a(8, close(_area(lambda t: abs(cos(t)), 0, 2 * pi) / (2 * pi), 2 / pi, 1e-5) and _all([(pi / 4 * 213 * 2, "335"), (F(11, 14), "0.7857"), (pi / 4, "0.785"), (pi / 4 * sqrt(2), "1.11")]), says="(c) 335 cm.")
    mean = lambda f, T: _area(f, 0, T, 60000) / T
    lamp = lambda t: sin(2 * pi * 130 * t)
    hum = lambda t: 100 * sin(2 * pi * 50 * t)
    a(9, close(mean(lambda t: (lamp(t) + hum(t) + 2000) * lamp(t), 0.1), 0.5, 1e-5) and rounds_to(mean(lambda t: hum(t) * lamp(t), 0.03), "1.08") and rounds_to(mean(lambda t: lamp(t) ** 2, 0.03), "0.51") and _all([(2 * 1.59, "3.2"), (50 / (160 * pi) + 50 / (360 * pi), "0.144"), (0.1437 / 0.005, "29")]), says="(d) + 1.08, A = 3.2.")
    swing = lambda k2, n=2000: _area(lambda p: 1 / sqrt(1 - k2 * sin(p) ** 2), 0, pi / 2, n) / (pi / 2)
    three = [1 / sqrt(1 - 0.25 * sin(rad(d)) ** 2) for d in (15, 45, 75)]
    a(10, _all([(three[0], "1.00848"), (three[1], "1.06904"), (three[2], "1.14202"), (sum(three) / 3, "1.07318"), (swing(0.25), "1.0732")]) and all(close(cos(t) - cos(1), 2 * (sin(0.5) ** 2 - sin(t / 2) ** 2)) for t in (0.1, 0.6)), says="(e) 1.0732, the same.")
    C = lambda n: _area(lambda t: cos(t) ** n, 0, pi / 2)
    W = lambda m: math.prod((2 * k) ** 2 / ((2 * k - 1) * (2 * k + 1)) for k in range(1, m + 1))
    a(11, close(C(5), 8 / 15, 1e-6) and close(C(6), 5 * pi / 32, 1e-6) and close(C(7), 16 / 35, 1e-6) and _all([(W(1), "1.333"), (W(2), "1.422"), (W(3), "1.463"), (W(50), "1.563"), (F(16 * 16, 35 * 5), "1.4629"), (F(16 * 8, 5 * 15), "1.7067")]) and all(W(m) < pi / 2 < W(m) * (2 * m + 1) / (2 * m) for m in (1, 5, 40)), says="(b) 8/15, 5π/32, 16/35.")
    gauss = lambda p, q: _area(lambda t: 1 / sqrt((p * cos(t)) ** 2 + (q * sin(t)) ** 2), 0, pi / 2)
    p, q = 1.0, cos(rad(30))
    steps = []
    for _k in range(3):
        p, q = (p + q) / 2, sqrt(p * q)
        steps.append((p, q))
    a(12, close(gauss(3, 1), gauss(2, sqrt(3)), 1e-8) and close(gauss(1, cos(rad(30))), pi / 2 / p, 1e-8) and _all([(steps[0][0], "0.9330"), (steps[0][1], "0.9306"), (steps[1][0], "0.9318"), (steps[1][1], "0.9318"), (1 / 0.9318, "1.0732")]), says="1/0.9318 = 1.0732 ✓.")
    edge = lambda t: sqrt(900 * sin(t) ** 2 + 400 * cos(t) ** 2)
    a(13, _all([(2 * pi * sqrt(650), "160.2"), (2 * pi * 25, "157.1"), (edge(rad(22.5)), "21.754"), (edge(rad(67.5)), "28.754"), (2 * pi * 25.254, "158.7"), (4 * _area(edge, 0, pi / 2), "158.65"), (2 * pi * 15, "94.2"), (2 * pi * sqrt(450), "133.3")]), says="(b) 160.2 m. (c) 157.1 m. (d) 158.7 m.")

    J1 = lambda t: sin(t) + (pi - t) * cos(t)
    a("paper, (b)", all(close(_area(lambda f: cos(f) * cos(f - t), t - pi / 2, pi / 2), J1(t) / 2, 1e-5) for t in (0.4, 1.3, 2.6)) and close(_area(lambda r: r**3 * exp(-r * r / 2), 0, 12), 2, 1e-5), says="= \\tfrac12 J_1")
    a("paper, (c)", all(close(_area(lambda f: 1 / (1 - cos(t) * cos(f)), 0, pi / 2), (pi - t) / sin(t), 1e-5) for t in (0.4, 1.3, 2.6)), says="the result is (π − θ)/sin θ ✓")
    chain = [pi / 2]
    for _k in range(32):
        chain.append(acos(J1(chain[-1]) / pi))
    a("paper, (d) and (e)", _all([(1 / pi, "0.318"), (deg(chain[1]), "71.4"), (deg(chain[2]), "60.4"), (deg(chain[3]), "52.8"), (deg(chain[32]), "13")]) and all(sin(t) - t * cos(t) > 0 for t in (0.1, 1, 2, 3.1)), says="90° → 71.4° → 60.4° → 52.8°")


# ----- 10.8 integrating rational functions -----


@page(S + "integrating-rational-functions/")
def _(a):
    ln, sqrt, atan, pi, deg = math.log, math.sqrt, math.atan, math.pi, math.degrees
    same = lambda f, lo, hi, value, tol=1e-4: abs(_area(f, lo, hi, 20000) - value) < tol * (1 + abs(value))
    train = lambda v: 10 * (30 * ln(20 / abs(30 - v)) - (v - 10))
    a("opening and step 2", _all([(train(v), text) for v, text in ((15, "36"), (20, "108"), (25, "266"), (29, "709"), (29.9, "1390"))]) and same(lambda v: 10 * v / (30 - v), 10, 29, train(29)) and _all([(train(25) - train(20), "158"), (10 * (900 * ln(20) - 570 - 370.5), "17557")]) and same(lambda v: 10 * v * v / (30 - v), 10, 29, 17556.6), says="17{,}557 \\text{ metres}")
    a("step 3", _all([(train(35), "166"), (10 * (30 * ln(5) + 4), "523")]) and close(train(31) - train(35), 10 * (30 * ln(5) + 4)), says="T = 10(30 ln 5 + 4) = 523 seconds")
    a("steps 4 and 5", _all([(2 * ln(3), "2.197"), (3 * ln(1.5), "1.216"), (2 * ln(3) + 3 * ln(1.5), "3.414"), (3 * ln(3) + 8 / 3, "5.963"), (10 * (ln(3) - ln(31 / 11)), "0.625"), (100 * (ln(3) - ln(3.01 / 1.01)), "0.662")]) and same(lambda x: (5 * x - 4) / ((x - 2) * (x + 1)), 3, 5, 3.41362) and same(lambda x: (3 * x + 1) / (x - 1) ** 2, 2, 4, 5.9625), says="Together 3.414.")
    a("step 6", same(lambda x: (3 * x + 5) / (x * x - 4 * x + 13), 2, 6, 3 * ln(5 / 3) + 11 / 3 * atan(4 / 3)) and _all([(3 * ln(5 / 3), "1.5325"), (11 / 3 * 0.9273, "3.4001"), (atan(4 / 3), "0.9273"), (1.5325 + 3.4001, "4.933")]), says="1.5325 + 3.4001 ")
    a("step 8", all(same(lambda x: 1 / (x * x + b * b) ** 2, 0, 2, (atan(2 / b) + 2 * b / (4 + b * b)) / (2 * b**3)) for b in (0.8, 1.0, 2.5)), says="\\frac{1}{2b^3}")
    k = 0.11
    lye = lambda x: 50 / k * (ln(0.03 / abs(0.03 - x)) - ln(0.05 / abs(0.05 - x)))
    a("example 1", same(lambda x: 1 / (k * (0.05 - x) * (0.03 - x)), 0, 0.027, lye(0.027)) and _all([(50 / k, "454.5"), (lye(0.027), "694"), (lye(0.0297), "1684"), (454.5 * 3.704, "1683"), (lye(0.035), "267"), (ln(2) / 0.0022, "315"), (0.027 / (k * 0.05 * 0.03), "164")]) and 3557 < 0.027 / (k * 0.023 * 0.003) < 3560, says="A calm, positive, wrong number.")
    a("example 2", _all([(25 / 98 * ln(9), "0.56"), (25 / 19.6 * ln(225), "6.9"), (6.9 / 0.56, "12.3"), (2500 / 25 - 1, "99")]) and same(lambda v: 25 / 9.8 / (v * v - 25), 6, 50, 25 / 98 * ln(9)) and same(lambda v: 25 / 9.8 * v / (v * v - 25), 6, 50, 25 / 19.6 * ln(225)), says="0.2551 \\cdot \\ln 9 = 0.56")
    wind = lambda v: 25000 * v / (75000 - 2500 * v - v**3)
    adds = lambda n: sum(wind(10 + 15 * (j + 0.5) / n) for j in range(n)) * 15 / n
    p = 24.3
    for _k in range(20):
        p -= (p**3 + 2500 * p - 75000) / (3 * p * p + 2500)
    q = 75000 / p
    st = 25000 * p / (2 * p * p + q)
    e, d = p / 2, sqrt(q - p * p / 4)
    parts = [st * ln((p - 10) / (p - 24)), st * ln(math.hypot(24 + e, d) / math.hypot(10 + e, d)), -(st * q / p + st * e) / d * (atan((24 + e) / d) - atan((10 + e) / d))]
    a("example 3", _all([(adds(5), "741"), (adds(10), "8285"), (adds(15), "-176"), (adds(30), "2984"), (adds(100), "81"), (adds(1000), "711"), (p, "24.277"), (q, "3089.4"), (e, "12.138"), (d, "54.24"), (st, "142.2"), (parts[0], "560.7"), (parts[1], "15.2"), (parts[2], "-73.2"), (sum(parts), "503"), (train(24), "221")]) and same(wind, 10, 24, sum(parts)), says="Together 503 seconds.")

    a(1, _all([(ln(4), "1.386"), (-ln(2), "-0.693"), (ln(5) / 2, "0.805"), (ln(2 / 3), "-0.405")]) and same(lambda x: 1 / (2 * x + 3), 0, 6, ln(5) / 2) and same(lambda x: 1 / (x - 2), -4, -1, -ln(2)), says="(c) none. (d) ½ ln 5.")
    a(2, _all([(4 - ln(5), "2.391"), (4 + 3 * ln(5), "8.828"), (12 - 2 * ln(9), "7.606")]) and same(lambda x: x / (x + 1), 0, 4, 4 - ln(5)) and same(lambda x: (x * x + 2) / (x + 1), 0, 4, 4 + 3 * ln(5)) and same(lambda x: (6 * x - 1) / (2 * x + 1), 0, 4, 12 - 2 * ln(9)), says="(a) 2.391. (b) 8.828. (c) 7.606.")
    a(3, same(lambda x: (x + 7) / ((x - 1) * (x + 3)), 2, 5, ln(10)) and same(lambda x: 12 / (x * (x - 2) * (x + 4)), 3, 6, -1.5 * ln(2) + ln(4) + ln(10 / 7) / 2) and rounds_to(-1.5 * ln(2) + ln(4) + ln(10 / 7) / 2, "0.525"), says="(a) ln 10 = 2.303. (b) 0.525.")
    a(4, same(lambda x: (x + 5) / (x + 2) ** 2, 0, 2, ln(2) + 0.75) and same(lambda x: (x * x + x + 2) / (x * x * (x + 1)), 1, 3, -ln(3) + 4 / 3 + 2 * ln(2)) and _all([(ln(2) + 0.75, "1.443"), (-ln(3) + 4 / 3 + 2 * ln(2), "1.621")]), says="(a) 1.443. (b) 1.621.")
    near = {5: ln(1.5) / 4, 9: 1 / 12, 13: (atan(3) - atan(2)) / 2}
    a(5, all(same(lambda x: 1 / (x * x + 6 * x + c), 1, 3, v, 1e-6) for c, v in near.items()) and _all([(near[5], "0.101"), (near[9], "0.083"), (near[13], "0.071"), (atan(3), "1.2490"), (atan(2), "1.1071")]), says="½(arctan 3 − arctan 2) = 0.071.")
    drug = lambda hi, lo: 0.1 * (hi - lo) + 0.5 * ln(hi / lo)
    a(6, same(lambda c: (c + 5) / (10 * c), 20, 40, drug(40, 20)) and _all([(drug(40, 20), "2.35"), (drug(20, 10), "1.35"), (drug(10, 5), "0.85"), (drug(2.5, 1.25), "0.47"), (0.5 * ln(2) * 24, "8.3"), (F(5 * 8, 2), "20"), (F(5 * 9, 1), "45"), (400 / 45, "8.9")]), says="(a) 2.35 days. (b) 1.35, 0.85 and 0.47 days.")
    flux = 4e-5 * ln(1.194 / 0.006)
    a(7, same(lambda x: 2e-5 * (1 / x + 1 / (1.2 - x)), 0.006, 1.194, flux, 1e-3) and _all([(flux * 1e4, "2.12"), (ln(199), "5.293"), (ln(399), "5.989"), ((ln(399) / ln(199) - 1) * 100, "13"), (100 * pi * flux * 1000, "66.5"), (ln(2) / ln(199) * 100, "13"), (100 * pi * 4e-5 * ln(2) * 1000, "8.7"), (2e-5 * 2 / 0.6 * 1e5, "6.7")]), says="(d) 66.5 V; with the cable 8.7 V.")
    a(8, _all([(1000 / 45 * ln(10), "51.2"), (1000 / 27.5, "36.4"), (1000 * (100 * ln(10) - 45), "185259"), (F(95**2 - 50**2, 2), "3262.5"), (185258.5 / 3262.5, "56.8")]) and same(lambda n: 1000 * n / (100 - n), 50, 95, 185258.5), says="(a) 51.2 ms. (b) 36.4 ms. (c) 56.8 ms.")
    sun = lambda y: ln((1 + y) / (1 - y)) / 4 + atan(y) / 2
    a(9, same(lambda y: 1 / (1 - y**4), 0.5, 0.9, sun(0.9) - sun(0.5)) and _all([(sun(0.9), "1.1025"), (sun(0.5), "0.5065"), (745 * (sun(0.9) - sun(0.5)), "444"), (745 / 3 * (8 - 1 / 0.729), "1646"), (ln(10) / 4 * 745, "429"), (0.4 / 0.9375 * 745, "318"), (0.4 / 0.3439 * 745, "867")]), says="(b) 444 s. (c) 1,646 s. (d) 429 s.")
    basin = lambda h: 10000 * (2 * ln(2 / (2 - sqrt(h))) - sqrt(h))
    a(10, same(lambda h: 5000 / (2 - sqrt(h)), 0, 2.25, basin(2.25)) and _all([(basin(1), "3863"), (basin(2.25), "12726"), (basin(3.5) / 3600, "10.0"), (basin(3.5) / 100, "361"), (15000 / 3600, "4.2"), (basin(1) / 60, "64"), (basin(2.25) / 3600, "3.5")]), says="(c) 64 min and 3.5 h.")
    better = lambda x: (ln((x * x + sqrt(2) * x + 1) / (x * x - sqrt(2) * x + 1)) / 2 + atan(sqrt(2) * x + 1) + atan(sqrt(2) * x - 1)) / (2 * sqrt(2))
    a(11, same(lambda x: 1 / (1 + x**4), 0, 3, better(3) - better(0)) and abs(better(1e7) - better(0) - pi / (2 * sqrt(2))) < 1e-6 and all(close(1 / (1 + x**4), ((x + sqrt(2)) / (x * x + sqrt(2) * x + 1) - (x - sqrt(2)) / (x * x - sqrt(2) * x + 1)) / (2 * sqrt(2))) for x in (0.0, 0.6, 2.2)) and _all([(pi / (2 * sqrt(2)), "1.111"), (pi / 2, "1.571")]), says="so π/(2√2) = 1.111.")
    a(12, abs(_area(lambda x: (x * (1 - x)) ** 4 / (1 + x * x), 0, 1) - (22 / 7 - pi)) < 1e-9 and F(1, 9) - F(4, 8) + F(6, 7) - F(4, 6) + F(1, 5) == F(1, 630) and F(1, 7) - F(4, 6) + 1 - F(4, 3) + 4 == F(22, 7) and _all([(22 / 7 - 1 / 630, "3.14127"), (22 / 7 - 1 / 1260, "3.14206")]) and 22 / 7 - 1 / 630 < pi < 22 / 7 - 1 / 1260, says="(d) 3.14127 < π < 3.14206")
    fr = lambda c: lambda x: (x * x + c) / (x * x - 1) ** 2
    a(13, same(fr(1), 2, 3, 7 / 24) and same(fr(0), 2, 3, 7 / 48 + ln(1.5) / 4) and _all([(7 / 24, "0.2917"), (7 / 48, "0.1458"), (ln(1.5) / 4, "0.1014"), (7 / 48 + ln(1.5) / 4, "0.247")]), says="(b) (1 − c)/4. (c) c = 1. (d) 0.2917 and 0.247.")

    const = lambda s, t, c, q=28: ((1 + q * c) * -ln(1 - s) + (60 - q) * c * s) / t
    a("paper, (a)", all(same(lambda x: (c + w - x * (1 - w * q)) / (c - x), 0, 0.6 * c, (1 - w * q) * 0.6 * c + w * (1 + c * q) * ln(2.5)) for c, w, q in ((0.333, 1 / 60, 28), (0.0833, 1 / 60, 0))), says="k(1 + aq)")
    a("paper, (c) and (d)", _all([(const(0.2137, 117, 0.333), "0.0407"), (const(0.9, 208, 0.0833), "0.0484"), (const(0.2137, 117, 0.333, 0), "0.0385"), (const(0.9, 208, 0.0833, 0), "0.0327"), (const(0.9834, 1052, 0.333, 0), "0.0226"), (const(0.575, 90, 0.0833), "0.0487")]), says="(c) 0.0407 and 0.0484. (d) 0.0385 and 0.0327: it falls.")
    a("paper, (e) and (f)", _all([(const(0.611, 0.05, 0.0208), "38"), (const(0.9834, 1052, 0.333), "0.0502"), (const(0.9734, 1052, 0.333), "0.0455"), (const(0.972, 1497, 0.0416), "0.0060"), (const(0.99, 1372, 0.0208), "0.0058")]), says="(e) 88 must be 38. (f) 0.0455 instead of 0.0502.")


# ----- 10.9 numerical integration -----


def _rule(f, a, b, n, kind="S"):
    """T, M or S with n equal strips."""
    h = (b - a) / n
    if kind == "M":
        return h * sum(f(a + (k + 0.5) * h) for k in range(n))
    w = lambda k: (0.5 if k in (0, n) else 1) if kind == "T" else (1 if k in (0, n) else 4 if k % 2 else 2) / 3
    return h * sum(w(k) * f(a + k * h) for k in range(n + 1))


@page(S + "numerical-integration/")
def _(a):
    ln, sqrt, pi, exp = math.log, math.sqrt, math.pi, math.exp
    lid, belly = pi * 28**2, pi * 35**2
    a("opening and step 1", _all([(lid, "2463"), (belly, "3848"), (90 * lid / 1000, "221.7"), (90 * belly / 1000, "346.4"), (180 * belly / 1000, "692.7"), ((180 * belly + 90 * lid) / 3000, "304.8")]), says="304.8 \\text{ litres}")
    barrel = lambda x: pi * (35 - 7 * ((x - 45) / 45) ** 2) ** 2
    a("the barrel, stave bent like a parabola", rounds_to(_area(barrel, 0, 90, 4000) / 1000, "303.0") and rounds_to(304.8 / 303 * 1000 - 1000, "6"), says="The exact volume is then 303.0 litres.")
    a("step 2", all(close(_rule(f, lo, hi, 2), v) for f, lo, hi, v in ((lambda x: x**3, 0, 2, 4), (lambda x: 7 * x * x - x + 2, -1, 5, 7 * 42 - 12 + 12), (lambda z: pi * (4 - z * z), -2, 2, 4 / 3 * pi * 8), (lambda z: 9 * (z / 5) ** 2, 0, 5, 15))), says="its two outer readings cancel.")
    inv = lambda x: 1 / x
    a("step 3", _all([(_rule(inv, 1, 2, 4, "T"), "0.69702"), (_rule(inv, 1, 2, 4), "0.69325"), (_rule(inv, 1, 2, 4, "T") - ln(2), "0.0039"), (_rule(inv, 1, 2, 4) - ln(2), "0.0001")]), says="The first misses by 0.0039, the second by 0.0001.")
    miss = lambda n, kind: _rule(inv, 1, 2, n, kind) - ln(2)
    a("step 4", _all([(miss(n, k), t) for n, row in ((2, "0.0152 -0.0074 0.0013"), (4, "0.0039 -0.0019 0.00011"), (8, "0.00097 -0.00049 0.0000074"), (16, "0.00024 -0.00012 0.0000005")) for k, t in zip("TMS", row.split())]) and 15 < miss(8, "S") / miss(16, "S") < 16, says="0.0000074")
    bell = lambda x: exp(-x * x)
    fourth = lambda x: (16 * x**4 - 48 * x * x + 12) * bell(x)
    grid = [k / 1000 for k in range(1001)]
    second = lambda x: (4 * x * x - 2) * bell(x)
    a("step 5", _all([(_rule(bell, 0, 1, 4), "0.74686"), (0.25**4 / 180 * 12, "0.00026"), (_rule(bell, 0, 1, 4) - _area(bell, 0, 1, 20000), "0.00003"), (_area(bell, 0, 1, 20000), "0.746824")]) and max(abs(fourth(x)) for x in grid) == 12 and max(abs(second(x)) for x in grid) == 2 and 570 < sqrt(2 / 12 / 5e-7) < 580 and 18 < (12 / 180 / 5e-7) ** 0.25 < 20 and 0.7466 < 0.74686 - 0.00026 + 1e-9 and 0.74686 + 0.00026 < 0.7472, says="The area lies between 0.7466 and 0.7472.")
    a("step 5, fourth derivative", all(abs((bell(x + 0.02) * -4 + bell(x - 0.02) * -4 + bell(x + 0.04) + bell(x - 0.04) + 6 * bell(x)) / 0.02**4 - fourth(x)) < 0.05 for x in (0, 0.4, 0.9)), says="(16x⁴ − 48x² + 12) $$e^{-x^2}$$")
    a("step 6", _all([(0.69325 - 0.69444, "-0.00119"), (-0.00119 / 15, "-0.00008"), (miss(4, "S"), "0.00011")]) and all(2.75 < (_rule(sqrt, 0, 1, n) - 2 / 3) / (_rule(sqrt, 0, 1, 2 * n) - 2 / 3) < 2.9 for n in (8, 64)), says="It is too large by 0.00011.")
    turn = lambda t: 1 / (5 + 3 * math.cos(t))
    a("step 8", _all([(_rule(turn, 0, 2 * pi, n, k), t) for n, k, t in ((4, "T", "1.610066"), (8, "T", "1.571275"), (16, "T", "1.5707964"), (4, "S", "1.492257"), (8, "S", "1.558345"), (16, "S", "1.570637"))] + [(pi / 2, "1.570796"), (0.0625 / 12 * 0.75, "0.0039"), (0.69702 - 0.00391, "0.69311")]), says="0.69702 − 0.00391 = 0.69311")
    a("step 9", all(close(h * (y0 - y1) / ln(y0 / y1), _area(lambda x: y0 * exp(-ln(y0 / y1) / h * x), 0, h, 20000)) or abs(h * (y0 - y1) / ln(y0 / y1) - _area(lambda x: y0 * exp(-ln(y0 / y1) / h * x), 0, h, 20000)) < 1e-6 for h, y0, y1 in ((2, 40, 24), (4, 5, 2))), says="For such a curve this rule is exact with two readings")
    f, f2 = (lambda x: math.sin(2 * x) + x**3), (lambda x: -4 * math.sin(2 * x) + 6 * x)
    h = 0.7
    a("derivation", abs(_area(lambda x: x * (h - x) / 2 * f2(x), 0, h, 20000) - (h / 2 * (f(0) + f(h)) - _area(f, 0, h, 20000))) < 1e-8 and close(_rule(lambda x: x**4, -h, h, 2) - 2 / 5 * h**5, 4 * h**5 / 15) and close(4 / 15, 24 / 90), says="4h⁵/15 = 24 · h⁵/90")

    y = [0, 4.1, 6.6, 7.9, 8.4, 8.4, 8.0, 6.3, 3.0]
    simp = lambda v, h: h / 3 * (v[0] + v[-1] + 4 * sum(v[1:-1:2]) + 2 * sum(v[2:-1:2]))
    trap = lambda v, h: h * (sum(v) - (v[0] + v[-1]) / 2)
    ship = 2 * simp(y, 10)
    a("example 1", _all([(sum(y[1:8:2]), "26.7"), (sum(y[2:8:2]), "23.0"), (ship, "1039"), (2 * simp(y[::2], 20), "1043"), ((1043 - 1039) / 15, "0.3"), (2 * trap(y, 10), "1024"), (ship * 0.01 * 1.025, "10.6"), (216 / 10.6, "20"), (80 * 16.8, "1344"), (ship / 1344 * 100, "77")]), says="That is 10.6 tonnes.")
    c = [0, 1.2, 4.9, 8.0, 7.4, 5.0, 2.9, 1.6, 0.9]
    rate = ln(1.6 / 0.9) / 3
    whole = simp(c, 3) + 0.9 / rate
    a("example 2", _all([(simp(c, 3), "94.5"), (simp(c[::2], 6), "93.8"), ((94.5 - 93.8) / 15, "0.05"), (rate, "0.192"), (0.9 / 0.192, "4.7"), (8 / 99.2, "0.0806"), (8 / whole * 60, "4.8"), (8 / 94.5 * 60, "5.1")]), says="(c) 4.8 litres a minute.")
    ring = lambda x: 4 * sqrt(max(0.0, 1 - x * x))
    s8, s16, s32 = (_rule(ring, 0, 1, n) for n in (8, 16, 32))
    a("example 3", _all([(s8, "3.12119"), (s16, "3.13440"), (s32, "3.13905"), ((s16 - s8) / (s32 - s16), "2.84"), ((s32 - s16) / 15, "0.0003"), (pi - s32, "0.0025"), (3.13905 + 0.00465 / 1.84, "3.14158")]) and 8 < (pi - s32) / ((s32 - s16) / 15) < 8.5 and close(_rule(lambda t: 4 * math.cos(t) ** 2, 0, pi / 2, 2, "T"), pi), says="\\frac{0.00465}{1.84} = 3.14158")

    a(1, close(_rule(lambda x: x * x - 3 * x + 5, 0, 4, 2), 52 / 3) and close(_area(lambda x: x * x - 3 * x + 5, 0, 4), 52 / 3) and close(_rule(lambda x: x**3, 1, 3, 2), 20) and close(_rule(lambda x: x**4, 0, 2, 2) - 6.4, 2 / 180 * 24), says="(c) 6.667 instead of 6.4.")
    g = lambda x: sqrt(1 + x**3)
    a(2, _all([(_rule(g, 0, 2, 4, "T"), "3.2833"), (_rule(g, 0, 2, 4), "3.2396"), (_rule(g, 0, 2, 2), "3.2190"), ((3.2396 - 3.2190) / 15, "0.0014"), (_area(g, 0, 2, 20000), "3.2413")]), says="with a miss of about 0.0014, so 3.241.")
    step = lambda x: 1.0 if x > 0.3 else 0.0
    a(3, _all([(_rule(fn, 0, 1, n), t) for fn, row in ((sqrt, "0.6631 0.6654 0.6662"), (lambda x: abs(x - 0.3), "0.2917 0.2896 0.2901"), (step, "0.7083 0.7292 0.6979"), (lambda x: 1 / (1 + x), "0.693155 0.693148 0.693147")) for n, t in zip((8, 16, 32), row.split())]), says="A edge, 0.6666. B corner. C jump.")
    ok = lambda n, p, d: 2 * (2 / n) ** p / d <= 1e-6
    a(4, ok(817, 2, 12) and not ok(816, 2, 12) and ok(22, 4, 180) and not ok(20, 4, 180) and rounds_to(2 * (2 / 22) ** 4 / 180 * 1e7, "7.6"), says="817 and 22.")
    bow = lambda x: 1 / (1 + x * x)
    a(5, _all([(_rule(bow, 0, 1, 4, "T"), "0.782794"), (0.0625 / 12 / 2, "0.002604"), (_rule(bow, 0, 1, 4, "T") + 0.0625 / 24, "0.785398"), (pi / 4, "0.785398")]), says="repaired 0.785398.")
    dam = lambda x: 10 * (2 + x / 10) + 2 * (2 + x / 10) ** 2
    a(6, close(_rule(dam, 0, 60, 1, "T"), 7080) and close(_rule(dam, 0, 60, 2), 6360) and close(_area(dam, 0, 60), 6360) and close(_rule(dam, 0, 60, 2, "T"), 6540) and 720 * 14 == 10080 and 720 / 16 < 63.6 < 720 / 9 and rounds_to(720 / 6360 * 100, "11"), says="(d) 4 pieces.")
    pieces = ((2, 40, 24.3), (2, 24.3, 14.7), (4, 14.7, 5.4), (4, 5.4, 2.0))
    a(7, _all([(sum(h * (p + q) / 2 for h, p, q in pieces), "158.3"), (sum(h * (p - q) / ln(p / q) for h, p, q in pieces), "152.0"), (160 * (1 - exp(-3)), "152.0"), (158.3 / 152 * 100 - 100, "4")] + [(40 * exp(-0.25 * t), v) for t, v in ((2, "24.3"), (4, "14.7"), (8, "5.4"), (12, "2.0"))]) and all(rounds_to(h * (p - q) / ln(p / q), v) for (h, p, q), v in zip(pieces, ("63.0", "38.2", "37.1", "13.7"))), says="(a) 158.3. (b) 152.0.")
    motor = lambda m: 120 if m % 15 < 5 else 0
    day = lambda s, start: sum(motor(start + s * k) for k in range(24 * 60 * 15 // s)) / (24 * 60 * 15 // s) * 24 / 1000
    a(8, close(day(15, 2), 2.88) and close(day(15, 7), 0) and close(day(5, 2), 0.96) and abs(day(7, 2) - 0.96) < 0.002 and [7 * k % 15 for k in range(8)] == [0, 7, 14, 6, 13, 5, 12, 4] and sorted(7 * k % 15 for k in range(15)) == list(range(15)) and 24 * 4 == 96, says="(a) 0.96 kWh. (b) 2.88 kWh or 0.")
    p, q = 6378.137, 6356.752
    way = lambda t: sqrt((p * math.sin(t)) ** 2 + (q * math.cos(t)) ** 2)
    best = _rule(way, 0, pi / 2, 100, "T")
    a(9, _all([(_rule(way, 0, pi / 2, 1, "T"), "10001.958"), (_rule(way, 0, pi / 2, 2, "T"), "10001.965"), (best, "10001.96548"), (way(pi / 4), "6367.4535"), ((best - 10000) / 10000 * 100, "0.0197"), (pi / 2 * q, "9985"), (pi / 2 * p, "10019")]) and 0.006 < best - _rule(way, 0, pi / 2, 1, "T") < 0.0075 and abs(best - _rule(way, 0, pi / 2, 2, "T")) < 0.001, says="(a) 10,001.958 km. (b) 10,001.965 km.")
    pr = lambda x: (5 + x) / (10 + 6 * x)
    piece = (5 / 6 + 5 / 9 * ln(4)) / 20
    a(10, abs(_area(pr, 0, 5, 20000) / 20 - piece) < 1e-7 and _all([(0.25 * 0.375, "0.0938"), (piece, "0.0802"), (pr(2.5), "0.30"), (0.09375 / piece * 100 - 100, "17"), (_rule(pr, 0, 5, 2) / 20, "0.0813"), (_rule(pr, 0, 5, 2) / 20 / piece * 100 - 100, "1.3")]), says="(d) 17 per cent; 1.3 per cent.")
    t = 1 / sqrt(3)
    a(11, close(t * t * 2, 2 / 3) and _all([(1.5 - t / 2, "1.21132"), (1.5 + t / 2, "1.78868"), (inv(1.5 - t / 2), "0.82554"), (inv(1.5 + t / 2), "0.55907"), ((inv(1.5 - t / 2) + inv(1.5 + t / 2)) / 2, "0.69231"), ((inv(1.5 - t / 2) + inv(1.5 + t / 2)) / 2 - ln(2), "-0.0008"), (_rule(inv, 1, 2, 2), "0.69444")]), says="(c) 0.69231.")
    waves = lambda x: 0.25 + sum((-1 / 3) ** k * math.cos(k * x) / 2 for k in range(1, 40))
    a(12, all(abs(waves(x) - turn(x)) < 1e-9 for x in (0, 1, 2.5)) and all(abs(_rule(lambda x: math.cos(k * x), 0, 2 * pi, 8, "T")) < 1e-12 and abs(_rule(lambda x: math.sin(k * x), 0, 2 * pi, 8, "T")) < 1e-12 for k in range(1, 8)) and close(_rule(lambda x: math.cos(8 * x), 0, 2 * pi, 8, "T"), 2 * pi) and _all([(pi * 3.0**-8, "0.000479"), (_rule(turn, 0, 2 * pi, 8, "T") - pi / 2, "0.000479"), (pi * 3.0**-16 * 1e8, "7.3"), (ln(3.14e12), "28.8")]) and pi * 3.0**-27 < 1e-12 < pi * 3.0**-26, says="(b) 2π. (c) 0.000479. (d) 27.")
    ts = [_rule(inv, 1, 2, n, "T") for n in (1, 2, 4, 8)]
    ss = [(4 * v - u) / 3 for u, v in zip(ts, ts[1:])]
    rs = [(16 * v - u) / 15 for u, v in zip(ss, ss[1:])]
    a(13, all(close(s, _rule(inv, 1, 2, n)) for s, n in zip(ss, (2, 4, 8))) and _all(list(zip(ts, ("0.75", "0.708333", "0.697024", "0.694122"))) + list(zip(ss, ("0.694444", "0.693254", "0.693155"))) + list(zip(rs, ("0.693175", "0.693148")))) and rounds_to(((64 * rs[1] - rs[0]) / 63 - ln(2)) * 1e7, "3"), says="(c) 0.693175, 0.693148.")

    den, col, gap = (0.1, 0.1, 10), (0.5, 0.5, 0.9), (1.0, 0.7, 1.3)
    light, seen, plain, weights = 1.0, 0.0, 0.0, []
    for s, k, d in zip(den, col, gap):
        weights.append(light * (1 - exp(-s * d)))
        seen, plain, light = seen + weights[-1] * k, plain + light * s * d * k, light * exp(-s * d)
    a("paper, (c)", _all([(weights[0], "0.0952"), (weights[1], "0.0612"), (weights[2], "0.8437"), (seen, "0.8375"), (plain, "9.95"), (0.9 * 0.8437 * 13, "9.87")]) and abs(sum(weights) + light - 1) < 1e-12, says="(c) 0.8375, and 9.95 for the plain sum.")
    haze, wall = (lambda x: exp(-0.1 * (x - 2)) * 0.05), (lambda x: exp(-0.2 - 10 * (x - 4)) * 9)
    a("paper, (d)", abs(_area(haze, 2, 4) + _area(wall, 4, 6, 20000) - 0.8275) < 1e-4 and _all([(0.5 * (1 - exp(-0.2)), "0.0906"), (0.9 * exp(-0.2), "0.7369"), (0.5 * (1 - exp(-0.2)) + 0.9 * exp(-0.2), "0.8275")]), says="(d) 0.8275;")
    fog = lambda x: exp(-x * x / 2) * x * x / 2
    a("in code", rounds_to(_area(fog, 0, 2, 20000), "0.462809"), says="The exact value is 0.462809.")


# ----- 10.10 improper integrals -----


@page(S + "improper-integrals/")
def _(a):
    ln, sqrt, pi, exp, atan = math.log, math.sqrt, math.pi, math.exp, math.atan
    near = lambda x, y, tol=1e-4: abs(x - y) < tol * (1 + abs(y))
    r2 = sqrt(2) - 1
    rates = [lambda t: 60 * 2.0**-t, lambda t: 60 / (1 + r2 * t) ** 2, lambda t: 60 / (1 + t), lambda t: 60 / sqrt(1 + 3 * t)]
    whole = [lambda T: 60 / ln(2) * (1 - 2.0**-T), lambda T: 60 / r2 * (1 - 1 / (1 + r2 * T)), lambda T: 60 * ln(1 + T), lambda T: 40 * (sqrt(1 + 3 * T) - 1)]
    table = {2: "15.0 17.9 20.0 22.7", 5: "1.9 6.4 10.0 15.0"}
    a("opening, rates", all(close(r(0), 60) and close(r(1), 30) for r in rates) and all(rounds_to(r(t), w) for t, row in table.items() for r, w in zip(rates, row.split())), says="after 5 years")
    table = {10: "86.5 116.7 143.9 182.7", 100: "86.6 141.4 276.9 654.0", 1000: "86.6 144.5 414.5 2151.3"}
    a("opening, totals", all(near(_area(r, 0, 10, 4000), w(10)) for r, w in zip(rates, whole)) and all(rounds_to(w(T), t) for T, row in table.items() for w, t in zip(whole, row.split())), says="2,151.3")
    a("step 1", _all([(60 / ln(2), "86.6"), (60 / r2, "144.9"), (60 / 32 / ln(2), "2.7"), (whole[0](1e3) - whole[0](5), "2.7"), (1 - 2.0**-10, "0.999")]) and 1 / ln(2) < 1.5, says="So 1.875/0.693 = 2.7 million cubic metres are left in it.")
    piece = lambda p, lo: _area(lambda x: x**-p, lo, 2 * lo)
    a("step 2", all(near(piece(1, 2**k), ln(2)) and near(piece(2, 2**k), 0.5 ** (k + 1)) and near(piece(1.7, 2**k * 2) / piece(1.7, 2**k), 2**-0.7) for k in range(4)) and rounds_to(ln(2), "0.693"), says="Each piece has ln 2 = 0.693.")
    a("step 3", all(near(piece(p, 2.0 ** -(k + 1)) / piece(p, 2.0**-k), 2 ** (p - 1)) for p in (0.5, 1, 2) for k in (1, 3)) and close(5000 * 2 * 1.5, 15000) and near(1 + _area(lambda y: 1 / y**2, 1, 1000, 200000), 2, 1e-3) and rounds_to(sqrt(2) / 2, "0.71"), says="Together 2 ✓.")
    a("step 4", near(2 * (atan(1e6) - atan(0)), pi) and close(1.5 * 8 ** (2 / 3), 6) and close(6 - 1.5, 4.5) and rounds_to(ln(8), "2.08"), says="−1.5 from the left and 6 from the right, 4.5 together")
    a("step 5", _area(lambda x: exp(-x * x), 1, 12) < exp(-1) and rounds_to(exp(-1), "0.37"), says="the area under that is 1/e = 0.37")
    wave = lambda x: math.sin(x) / x if x else 1.0
    a("step 6", _all([(_area(wave, k * pi, (k + 1) * pi), w) for k, w in enumerate(("1.852", "-0.434", "0.257", "-0.183", "0.142", "-0.116"))]) and abs(_area(wave, 0, 400 * pi, 80000) - pi / 2) < 1e-3, says="1.852, −0.434, 0.257, −0.183")
    a("step 7", exp(-6.9) < 0.00101 and close(10 / (1e40) ** 0.1, 1e-3) and _all([(atan(10), "1.4711"), (atan(10) + 0.1, "1.5711"), (pi / 2, "1.5708")]) and 2900 < 1 / (atan(10) + 0.1 - pi / 2) < 3100 and abs(_rule(lambda u: u * u / (1 + u**4), 0, 1, 8) - (pi / 2 / sqrt(2) - _area(lambda x: 1 / (1 + x**4), 0, 1))) < 1e-4, says="= 1.4711 + 0.1 = 1.5711")
    a("step 8", _all([(whole[2](30), "206"), (whole[2](60), "247"), (whole[0](5), "84"), (whole[3](5), "120")]), says="It is \"206 million *in 30 years*, 247 in 60\".")

    a("example 1", close(2.5 * 2, 5) and _all([(2 * ln(400), "12.0"), (2 * ln(4000), "16.6"), (2 * ln(10), "4.6"), (0.64 / 2, "0.32")]) and near(_area(lambda s: 1 / (0.8 * sqrt(s)), 0.01, 4, 20000), 2.5 * (2 - 0.1)), says="B arrives after 5 seconds. A never arrives.")
    a("example 2", _all([(pi, "3.14"), (16 / pi, "5.1"), (2 * pi, "6.28"), (8 / (2 * pi), "1.3"), (2 * pi * ln(10), "14.5"), (2 * pi * ln(100), "28.9")]) and near(_area(lambda r: 2 * pi * r**-3, 1, 1000, 200000), pi, 1e-3), says="(b) 5.1 times and 1.3 times.")
    g = lambda t: 300 * (1 - (1 + t) ** -0.2)
    a("example 3", near(_area(lambda t: 60 / (1 + t) ** 1.2, 0, 27), g(27)) and _all([(g(6), "96.7"), (g(13), "123.0"), (g(27), "145.9"), (g(27) - g(26), "1"), (22.9 / 26.3, "0.871"), (22.9 * 0.871 / 0.129, "155"), (300 - g(27), "154")]) and rounds_to(g(31), "150") and close(g(99999), 270), says="300 − 145.9 = 154")

    a(1, near(_area(lambda x: 8 / x**3, 2, 400, 400000), 1) and near(_area(lambda x: 3 * exp(-x / 5), 0, 200), 15) and close(4 / 3 * 8, 32 / 3) and close(16**0.75, 8) and near(_area(lambda x: exp(2 * x), -20, 0), 0.5), says="(a) 1. (b) 15. (c) none. (d) 32/3. (e) ½.")
    a(2, near(_area(lambda u: 2 / (1 + u**3), 0, 1), 2 * _area(lambda u: 1 / (1 + u**3), 0, 1)) and close(-1 / (3 - 2) - (-1 / (0 - 2)), -1.5), says="(a) yes. (b) no. (c) yes, nothing is bad. (d) no. (e) yes.")
    a(3, near(_area(lambda x: x * exp(-x / 4), 0, 200, 4000), 16) and near(_area(ln, 1e-9, 1, 400000), -1, 1e-3), says="(a) 16. (b) −1.")
    grid = [1 + k / 7 for k in range(700)]
    a(4, all((3 + math.cos(x)) / x**2 <= 4 / x**2 and sqrt(x) / (x * x + x + 1) < x**-1.5 for x in grid) and all(1 / sqrt((x + 1) ** 2 - 1) > 1 / (x + 1) and 1 / ln(x + 1) > 1 / (x + 1) for x in grid), says="(a), (c), (d) converge. (b), (e) diverge.")
    cube = lambda x: 1 / (x**3 + x)
    a(5, 1 / (2 * 71**2) < 1e-4 < 1 / (2 * 70**2) and _all([(_area(cube, 1, 10, 4000), "0.341598"), (_area(cube, 1, 10, 4000) + 0.005, "0.346598"), (ln(2) / 2, "0.346574"), (0.346598 - 0.346574, "0.00002")]) and near(_area(lambda u: u / (1 + u * u), 0, 1), ln(2) / 2), says="(c) ½ ln 2 = 0.346574.")
    left = lambda t, tau: exp(-t / tau)
    a(6, close(80000 * 0.00375, 300) and close(50000 * 0.006, 300) and close(2000**2 / 50, 80000) and close(2000**2 / 80, 50000) and close(0.5 * 0.00015 * 2000**2, 300) and _all([(left(8, 3.75), "0.118"), (300 * (1 - left(8, 3.75)), "264"), (3.75 * ln(20), "11.2"), (left(8, 6), "0.264"), (300 * (1 - left(8, 6)), "221"), (100 * (1 - left(12.8, 6)), "88.2")]), says="(a) 300 J. (b) 264 J. (c) 11.2 ms.")
    a(7, close(50000 / 0.02, 2.5e6) and _all([(2.5e6 * exp(-2) / 1000, "338"), (50000 / 0.015 / 1e6, "3.3"), (2.5e6 * (1 - exp(-1.6)) / 1000, "1995")]) and close(50000 / 0.01, 5e6) and close(50000 / 0.005, 1e7), says="(b) 338,000. (c) 5 million, 10 million, no sum.")
    a.words(8)
    ten = lambda x: 30 / sqrt(2 * pi * x)
    a(9, _all([(ten(1e-3), "378"), (ten(1e-4), "1197"), (ten(1e-5), "3785"), (0.005 * 30 / sqrt(2 * pi) * 2 * 0.1, "0.0120"), (0.0036 / (2 * pi), "0.00057"), (sqrt(0.057), "0.24")]) and close(sqrt(0.1 / 10), 0.1), says="(b) No, 12 kN. (c) 10 per cent.")
    a(10, near(_area(lambda r: 0.72 / r**2, 1.41, 2000, 400000), 0.72 / 1.41, 1e-3) and _all([(0.72 / 0.511, "1.41"), (0.72 / 0.001, "720"), (720 / 0.511 / 100, "14")]), says="(c) 1.41 fm.")
    fold = lambda k: _area(lambda u: (1 + u**k) / ((1 + u * u) * (1 + u**k)), 0, 1)
    both = lambda k: _area(lambda u: 1 / ((1 + u * u) * (1 + u**k)) + u**k / ((1 + u * u) * (1 + u**k)), 0, 1)
    a(11, all(close(fold(k), both(k)) and near(both(k), pi / 4) for k in (0, 1, 2, 3.5)) and near(_area(lambda x: 1 / (1 + x * x) ** 2, 0, 300, 60000), pi / 4), says="(a) π/4.")
    a(12, near(_area(lambda u: 1 / u**2, ln(2), 2000, 800000), 1 / ln(2), 1e-3) and _all([(1 / ln(2), "1.443"), (ln(2) * exp(5), "102.9"), (ln(2) * exp(5) / ln(10), "44.7"), (10 / 12, "0.83"), (100 / 102, "0.98")]), says="(a) p > 1; 1.443.")
    a(13, near(_area(lambda x: pi / x**2, 1, 2000, 400000), pi, 1e-3) and rounds_to(2 * ln(1000), "13.8"), says="(d) ½ < q ≤ 1.")

    cut = lambda b: 0.7 / 0.3 * 2.1**0.7 * (b**0.3 - 2.1**0.3)
    dens = lambda x: 0.7 * 2.1**0.7 * x**-1.7
    a("paper, (d)", near(_area(lambda x: x * dens(x), 2.1, 382, 40000), cut(382)) and near(_area(dens, 2.1, 5000, 400000), 1 - (5000 / 2.1) ** -0.7) and _all([(0.7 / 0.3 * 2.1**0.7, "3.922"), (2.1**0.3, "1.249"), (382**0.3, "5.951"), (3820**0.3, "11.875"), (cut(382), "18.4"), (cut(3820), "41.7")]), says="(d) 18.4 and 41.7.")
    top = lambda al, lo, n: lo * n ** (1 / (al - 1))
    a("paper, (e)", _all([(top(2.37, 52.46, 580) / 10, "546"), (top(1.79, 323, 1711) / 1e6, "4.0"), (top(1.64, 0.794, 11697) / 1e6, "1.8"), (top(1.79, 323, 1711) / 231300, "17"), (top(1.64, 0.794, 11697) / 63096, "29"), (8009 / top(2.37, 52.46, 580), "1.5")]), says="| flares | 4,000,000 | 231,300 |")
    a("paper, (f)", all(near(_area(lambda u: u * (al - 1) * exp(-(al - 1) * u), 0, 60 / (al - 1), 8000), 1 / (al - 1)) for al in (1.2, 1.8, 3.5)), says="It exists for *every* α > 1")
    a("in code", rounds_to(1 / ln(2), "1.442695") and close(1 / 0.8, 1.25) and close(1 / 2.5, 0.4), says="The true value is 1.442695.")


# ----- 10.11 areas, volumes and lengths -----


@page(S + "areas-volumes-and-lengths/")
def _(a):
    ln, sqrt, pi, sin, cos = math.log, math.sqrt, math.pi, math.sin, math.cos
    near = lambda x, y, tol=1e-4: abs(x - y) < tol * (1 + abs(y))
    curve = lambda d, lo, hi, n=2000: _area(lambda x: sqrt(1 + d(x) ** 2), lo, hi, n)
    discs = lambda n: sum(pi * 16 * k * 9 / n for k in range(n)) * 9 / n
    edges = lambda n: sum(2 * pi * 4 * sqrt(k * 9 / n) for k in range(n)) * 9 / n
    table = {9: "1810 410", 90: "2013 448", 900: "2033 452"}
    a("opening", all(rounds_to(discs(n), t.split()[0]) and rounds_to(edges(n), t.split()[1]) for n, t in table.items()), says="| 90 | 2,013 cm³ | 448 cm² |")
    skin = pi / 12 * (208**1.5 - 512)
    a("opening, truth", _all([(8 * pi * 81, "2036"), (144 * pi, "452"), (skin, "651"), (288 * pi, "905"), (1 - 144 * pi / skin, "0.31")]) and near(_area(lambda z: 2 * pi * sqrt(16 * z + 64), 0, 9), skin), says="The real inside of the bowl has *651* square centimetres.")
    a("step 1", close(_area(lambda x: 3 * x - x * x, 0, 3), 4.5), says="= 13.5 - 9 = 4.5")
    a("step 2", close(F(4, 3) + F(19, 6), F(9, 2)) and close(_area(lambda y: y + 2 - y * y, -1, 2), 4.5) and near(_area(lambda x: sqrt(x) - x + 2, 1, 4), 19 / 6), says="so its length is *right minus left*")
    a("step 4", close(pi * (25 - 16), 9 * pi) and close(_area(lambda z: 16 * pi * z, 0, 9), 648 * pi), says="With R = 5 and r = 4 the ring has 9π and the wrong formula gives π.")
    a("step 5", close(_area(lambda r: 2 * pi * r * (9 - r * r / 16), 0, 12), 648 * pi) and close(9 * 144 / 2, 648) and close(12**4 / 64, 324), says="The same, as it must be.")
    a("step 6", rounds_to((2 * sqrt(5) + ln(2 + sqrt(5))) / 4, "1.478943") and near(curve(lambda x: 2 * x, 0, 1), 1.478943, 1e-6) and rounds_to(sqrt(1.01), "1.005"), says="only half a per cent longer")
    a("step 8", _all([(208**1.5, "2999.8"), (skin, "651.3"), (452 / 0.02, "22600")]) and close(4 * sqrt(5.0) * (2 / sqrt(5.0)), 8), says="That is 226 metres of travel.")

    H = 100 - sqrt(8400)
    lens = pi * H * H * (100 - H / 3)
    big = pi * 1600 * (100 - 40 / 3)
    a("example 1", _all([(sqrt(8400), "91.652"), (H, "8.348"), (2 * lens / 1000, "42.57"), (2 * lens / 1000 * 2.5, "106"), (pi * 1600 * 2 * H / 1000, "83.9"), (2 * big / 1e6 * 2.5, "2.2")]) and near(_area(lambda t: pi * (200 * t - t * t), 0, H), lens), says="The mass is 42.57 · 2.5 = 106 grams.")
    flow = lambda v: _area(lambda r: v(r) * 2 * pi * r, 0, 1)
    a("example 2", close(flow(lambda r: 1 - r * r), pi / 2) and _all([(0.3 * pi * 0.025**2 * 1000, "0.589"), (0.4 * pi * 0.025**2 * 1000, "0.785"), (2.5 / sqrt(2), "1.77"), (F(49, 60), "0.8167"), ((49 / 60) ** 7, "0.242")]) and close(2 * (F(7, 8) - F(7, 15)), F(49, 60)), says="This number, 0.242, stood in an international standard")
    straight = lambda d: (d + sqrt(d * d + 4)) / 2 / d * 1000
    def ring(d):
        return sum(sqrt(p * p + q * q - 2 * p * q * cos(d / 50)) for p in (49, 51) for q in (49, 51)) / 4 / d * 1000
    rows = {1: "1443 1443", 10: "1006 1004", 60: "1000 909", 120: "1000 665"}
    a("example 3", all(rounds_to(straight(1.25 * s), t.split()[0]) and rounds_to(ring(1.25 * s), t.split()[1]) for s, t in rows.items()) and _all([(sqrt(1.25**2 + 4), "2.358"), ((1.25 + 2.358) / 2, "1.804"), (800 * 1.804, "1443"), (60000**0.25, "15.7"), (60000**0.25 / 1.25, "12.5"), (3600 / 1000, "3.6"), (pi * 2500, "7854"), (100 * pi * 1.443, "453")]), says="| 60 s | 75 | 1,000 | 909 |")

    a(1, close(_area(lambda x: 4 * x - x * x, 0, 4), 32 / 3) and near(_area(lambda x: sin(x) - cos(x), pi / 4, 5 * pi / 4), 2 * sqrt(2)) and close(_area(lambda y: 8 - 2 * y * y, -2, 2), 64 / 3) and near(_area(lambda x: 2 * math.sinh(x), 0, ln(3)), 4 / 3), says="(a) 32/3. (b) 2√2. (c) 64/3. (d) 4/3.")
    a(2, close(_area(lambda x: 4 * (9 - x * x), -3, 3), 144) and _all([(36 * sqrt(3), "62.35"), (18 * pi, "56.55"), (sqrt(3) / 4, "0.433"), (pi / 8, "0.393")]), says="(a) 144. (b) 36√3 = 62.35. (c) 18π = 56.55.")
    a(3, near(_area(lambda x: 2 * pi * x * sqrt(x), 0, 4), 25.6 * pi, 1e-4) and close(_area(lambda y: 16 - y**4, 0, 2), 25.6) and close(F(4) * F(2, 3) * 8 - 8, F(40, 3)) and _all([(8 * pi, "25.1"), (25.6 * pi, "80.4"), (40 * pi / 3, "41.9")]), says="(a) 8π. (b) 128π/5. (c) the same. (d) 40π/3.")
    a(4, near(curve(sqrt, 0, 3), 14 / 3) and near(curve(lambda x: x / 2 - 1 / (2 * x), 1, math.e), (math.e**2 - 1) / 4 + 0.5) and near(curve(math.sinh, 0, 1), math.sinh(1)) and near(_area(lambda t: 6 * t * sqrt(1 + t * t), 0, 1), 2 * (2**1.5 - 1)) and _all([((math.e**2 - 1) / 4 + 0.5, "2.097"), (math.sinh(1), "1.175"), (2 * (2**1.5 - 1), "3.657"), (sqrt(21), "4.58"), (sqrt(13), "3.61")]), says="(a) 14/3. (b) 2.097. (c) 1.175. (d) 3.657.")
    a(5, close(F(1, 3) - F(1, 5), F(2, 15)) and close(F(1, 3) - F(1, 2) + F(1, 5), F(1, 30)) and close(2 * pi * 0.75 * 8 * 1.25, 15 * pi) and rounds_to(3 * sqrt(2), "4.24") and close(_area(lambda r: (30 - 3 * r) * 2 * r / 100, 0, 10), 10), says="(a) 2π/15. (b) 15π. (c) 3√2. (d) ½. (e) 10 mm.")
    slope = lambda x: pi / 3 * cos(pi * x / 6)
    wave = _rule(lambda x: sqrt(1 + slope(x) ** 2), 0, 12, 8, "T") / 12
    a(6, _all([(pi / 3, "1.0472"), (sqrt(1 + slope(0) ** 2), "1.4480"), (sqrt(1 + slope(1.5) ** 2), "1.2443"), (wave, "1.2341"), (12 * wave, "14.81"), (90 * wave, "111"), (90 * 1.274, "115"), ((pi / 3) ** 2 / 4, "0.274"), (4 * sqrt(13), "14.42"), (math.degrees(math.atan(pi / 3)), "46")]) and near(curve(slope, 0, 12) / 12, wave, 1e-3), says="(a) slope up to 1.047. (b) 14.8 cm per wave. (c) 111 cm. (d) 115 cm, too much.")
    cuts = [0, 3.1, 7.8, 11.2, 12.6, 11.0, 7.4, 2.9, 0]
    a(7, close(sum(cuts), 56) and close(sum(cuts[::2]), 27.8) and close(sum(cuts[1::2]), 28.2) and close(12.6 * 4 * 2 / 3, 33.6) and _all([((4 * 28.2 + 2 * 27.8) / 6, "28.1"), (30.1 / 28, "1.075"), (1.075 ** (1 / 3), "1.024")]), says="(a) 28.0 cm³. (b) 27.8 and 28.2, so the error is small. (c) 33.6 cm³.")
    a(8, close(_area(lambda z: 4 * (9 - z * z), -3, 3), 144) and rounds_to(2 * 9 * pi * 40, "2262") and close(144 * 90, 12960) and close(pi / 4 * 144, 36 * pi) and rounds_to(36 * pi, "113"), says="(a) a square, 4(9 − z²). (b) 144 m³. (c) 12,960 dollars.")
    a(9, _all([(32 * pi / 0.025, "4021"), (sqrt(20), "4.47"), (11 * pi / 0.025, "1382"), (5 * pi / 0.025, "628"), ((sqrt(20) - 2) / 4, "0.62")]) and close(4 / 0.025, 160) and close(160 * 8 * pi, 32 * pi / 0.025), says="(a) 40 m. (b) 4.47 cm. (c) 13.8 m and 6.3 m.")
    a(10, _all([(sin(math.radians(23.44)), "0.398"), ((1 - sin(math.radians(66.56))) / 2, "0.041"), (780 / 2 / 7151, "0.0545"), (35786 / 2 / (6371 + 35786), "0.424"), (1 / 0.0545, "18.3")]), says="(a) 39.8 per cent. (b) 4.1 per cent. (c) as shown. (d) 5.45 and 42.4 per cent; at least 19 and at least 4.")
    thick = 9 / 2 / 637.1e6
    a(11, close(_area(lambda z: 9 - z * z, -3, 3), 36) and near(4 * pi / 3 * 27, 36 * pi) and _all([(36 * pi, "113.1"), (thick * 1e9, "7.063"), (4 * thick * 1e8, "2.825"), (2 * pi * 637.1e6 / 1e9, "4.003"), (4 * thick * 2 * pi * 637.1e6, "113.1")]), says="(a) √(R² − 9). (b) 36π, for every ball.")
    tail = sum(2 / (n + 0.5) for n in range(1, 100001))
    a(12, _all([(tail, "23"), (2 * ln(1e5), "23"), (pi * pi / 3, "3.29")]) and 1 + pi * pi / 3 < 4.3, says="(a) at 1/n; at least 1/(n + ½). (b) no finite length.")
    a(13, _all([(2 * pi**2 * 30 * 6.25, "3701"), (4 * pi**2 * 30 * 2.5, "2961")]) and close(25.6 / (16 / 3) / 2, 2.4), says="(c) 3.7 litres, 2,961 cm². (d) x = 2.4.")

    a("paper, small layer", _all([(pi / 2, "1.571"), (sqrt(2) * pi / 2, "2.221"), (sqrt(2) * pi / 4, "1.111"), (sqrt(2) - 1, "0.414"), (sqrt(2) * pi / 4 + sqrt(2) - 1, "1.525")]) and 1.105 < pi / 2 / sqrt(2) < 1.115, says="= 1.111 + 0.414 = 1.525")
    a("paper, claim", _all([(sqrt(2) * 10 / sqrt(101), "1.407"), (2 * 10 / sqrt(101), "1.99")]) and 920 < (sqrt(2) * 10 / sqrt(101)) ** 20 < 935 and 9.4e5 < (20 / sqrt(101)) ** 20 < 1e6 and close(sqrt(2) ** 20, 1024) and 0.5**20 < 1e-6, says="1,024 times in 20 layers")


# ----- 10.12 averages and accumulated quantities -----


@page(S + "averages-and-accumulated-quantities/")
def _(a):
    ln, sqrt, pi, exp, cos = math.log, math.sqrt, math.pi, math.exp, math.cos
    near = lambda x, y, tol=1e-4: abs(x - y) < tol * (1 + abs(y))
    mean = lambda f, lo, hi: _area(f, lo, hi) / (hi - lo)
    centre = lambda w, lo, hi: _area(lambda x: x * w(x), lo, hi) / _area(w, lo, hi)
    tau = 0.8 / ln(9)
    fall = _area(lambda s: 75 + 45 * exp(-s / tau), 0, 0.8)
    beat = lambda t: 80 + 400 * t if t < 0.1 else 75 + 45 * exp(-(t - 0.1) / tau)
    high = sum(beat((k + 0.5) * 0.9 / 9000) > 100 for k in range(9000)) / 9000
    a("opening", _all([(tau, "0.364"), (fall, "74.56"), ((10 + fall) / 0.9, "94.0"), (0.8 / 0.364, "2.198")]) and close(80 + 40 / 3, 93.0 + F(1, 3)) and high < 1 / 3 and close(beat(0.9), 80), says="Together 84.56, and divided by 0.9 seconds that is 94.0.")
    a("step 3", close((40 * 40 + 120 * 120) / 160, 100) and close((40 + 120) / 2, 80), says="The averages are 80 and 100, and both are right.")
    a("step 4", close((3600 + 400) / 2, 2000) and close(1600 / 2000, 0.8) and _all([(sqrt(2000), "44.7"), (325 / sqrt(2), "230")]), says="√2,000 = 44.7 amperes")
    a("step 6", close(_area(lambda x: 0.8 * (40 - x), 0, 40), 640) and close(32 * 20, 640) and rounds_to(10 * 9.81 * 2, "196"), says="32 · 20 = 640.")
    a("step 7", close(centre(sqrt, 0, 4), 2.4) or near(centre(sqrt, 0, 4), 2.4) and close(8 / 2 / (16 / 3), 0.75) and close(F(64, 5) / F(16, 3), F(12, 5)), says="So x̄ = (64/5)/(16/3) = 2.4")

    work = 9810 * 4 * pi * F(31, 3)
    water = 4 * pi * 26 / 3
    lower = _area(lambda z: (1 + z) ** 2 * (2.5 - z), 0, 1) / (31 / 3)
    a("example 1", near(_area(lambda z: (1 + z) ** 2 * (2.5 - z), 0, 2), 31 / 3) and _all([(water, "108.9"), (work / 3.6e6, "0.35"), (2.5 - centre(lambda z: (1 + z) ** 2, 0, 2), "1.19"), (water * 9810 * 1.5 / 1e6, "1.60"), (work / 1e6, "1.27"), (108.9 * 9.81 * 1.19, "1271")]) and 0.42 < lower < 0.44 and close(7 / 26, 7 / 26) and water * 9810 * 1.5 / work < 1.27, says="W = 9,810 · 4π · 10.33 = 1,273,000 joules")
    sign = lambda x: 0.5 * (1 - x * x / 1.44)
    hole = 0.01 * pi
    a("example 2", close(_area(sign, 0, 1.2), 0.4) and close(centre(sign, 0, 1.2), 0.45) and near(_area(lambda x: sign(x) ** 2 / 2, 0, 1.2), 0.08) and _all([(3.2 * 9.81 * 0.15, "4.7"), ((0.18 - 0.3 * hole) / (0.4 - hole), "0.463"), (math.degrees(math.atan(20 / 45)), "24")]), says="The hook moves by 1.3 centimetres to the right")
    gaps = (3, 17, 6, 14, 10, 2, 18, 9, 11, 10)
    calm = (7, 13, 8, 12, 10, 7, 13, 9, 11, 10)
    wait = lambda g: sum(x * x for x in g) / 2 / sum(g)
    a("example 3", sum(gaps) == sum(calm) == 100 and close(wait(gaps), 6.3) and close(wait(calm), 5.23) and close(2 * wait(gaps), 12.6) and close(wait((0, 20)), 10), says="the mean wait is 5.23 minutes")

    e2 = exp(-2)
    a(1, close(mean(lambda x: x * x, 0, 3), 3) and near(mean(sqrt, 0, 4), 4 / 3) and _all([(sqrt(3), "1.73"), ((1 - e2) / 2, "0.432"), (-ln((1 - e2) / 2), "0.839"), ((1 + e2) / 2, "0.568"), (2 / (exp(2) - 1), "0.313"), ((exp(2) - 1) / 2, "3.19"), (16 / 9, "1.78")]), says="(a) 3 at 1.73. (b) 0.432 at 0.839. (c) 0.313 at 3.19. (d) 1.333 at 1.78.")
    a(2, close(8 - 3 * 1, 5) and near(mean(lambda t: 5 + 2 * cos(pi * t / 12), 0, 24), 5) and rounds_to(3 * pi / 4, "2.356") and near(mean(lambda x: abs(x - 2), 0, 8), 2.5) and near(mean(lambda x: abs(x) ** 3, -2, 2), 2), says="(a) 5. (b) 5. (c) 2.356. (d) 2.5. (e) 0 and 2.")
    town = 8000 * pi * 9 * (1 - 3 * e2)
    a(3, close(mean(lambda t: 2.4 - 0.2 * t, 0, 6) * 6, 10.8) and close(_area(lambda x: 3 - 0.5 * x, 0, 4), 8) and close(_area(lambda x: 40 + 15 * x, 0, 2), 110) and near(_area(lambda r: 4000 * exp(-r / 3) * 2 * pi * r, 0, 6), town) and 133500 < town < 134500 and _all([(town / 36 / pi / 10, "119"), (4000 * e2, "541")]), says="(a) 10.8 kWh. (b) 8 kg. (c) 110 J. (d) about 134,000 people.")
    a(4, close(100 * 0.01, 1) and close(100 * 0.04 - 1, 3) and rounds_to(900 * 9.81 * 60, "529740") and close(900 * 60, 1800 * 30) and _all([(2 * 529740 / 12000, "88"), (60 * ln(2), "41.6")]), says="(a) 1 J and 3 J. (b) 1.06 MJ, 88 seconds. (c) 41.6 J.")
    a(5, close(F(4 + 18 + 80, 20), F(51, 10)) and close(_area(lambda x: x * x / 2, 0, 6) / 9, 4) and close(_area(lambda x: x * x / 8, 0, 6) / 9, 1) and _all([(4 / 3 / pi, "0.424"), (centre(lambda z: (1 + z) ** 2, 0, 2), "1.31"), (26 / 3, "8.667")]), says="(a) 5.1. (b) (4, 1).")
    drop = lambda w: (w + sqrt(w * w + 100 * 20 * w)) / 50
    a(6, _all([(70 * 9.81, "686.7"), (drop(686.7), "40.9"), (20 + drop(686.7), "60.9"), (50 * 40.9, "2045"), (95 * 9.81, "932"), (drop(95 * 9.81), "51.7"), (20 + drop(95 * 9.81), "71.7")]) and 2.9 < drop(686.7) * 50 / 686.7 < 3.1, says="(b) 60.9 m. (c) 2,045 N, about three times the weight. (d) No: 71.7 m.")
    lake = lambda z: 4 + 18 * exp(-z / 5)
    a(7, _all([(mean(lake, 0, 20), "8.4"), (_area(lambda z: (1 - z / 20) * lake(z), 0, 20) / 10, "10.8"), (90 * (1 - exp(-4)), "88.35"), (25 * (1 - 5 * exp(-4)), "22.71"), (5 * (1 - exp(-4)), "4.908"), (20 * (1 - sqrt(0.5)), "5.9")]) and lake(5.86) > 9.5, says="(a) 8.4 degrees. (b) 10.8 degrees.")
    load = lambda u: 0.5 + u / 6
    a(8, close(_area(load, 0, 6), 6) and close(centre(load, 0, 6), 3.5) and all(close(6 * (1 + u) / 5 + 2, r) and close(6 - 6 * (1 + u) / 5 + 3, f) for u, r, f in ((3.5, 7.4, 3.6), (2.5, 6.2, 4.8), (3, 6.8, 4.2))), says="(a) 4.5 m. (b) 3.6 t and 7.4 t, not legal. (c) 4.8 t and 6.2 t, legal. (d) 4.2 t and 6.8 t, legal.")
    can = lambda h: (90 + 13.75 * h * h) / (15 + 27.5 * h)
    low = (-15 + sqrt(225 + 4950)) / 27.5
    a(9, rounds_to(low, "2.07") and close(can(low), low) and close(can(0), 6) and close(can(12), 6) and can(low) < min(can(low - 0.1), can(low + 0.1)), says="(b) 6 cm both times. (c) When the level is at the centre of mass. (d) 2.07 cm.")
    a(10, close(F(72, 18), 4) and close(F(72 - 54, 18 - 12), 3) and rounds_to(768 / 36 / pi, "6.79") and near(_area(lambda t: 576 * cos(t) ** 3, -pi / 2, pi / 2), 768) and rounds_to((5.33 / 6) ** 2, "0.79") and close(4 / 40 * 60, 6), says="(a) 3 km and 6 km. (b) 4 km. (c) 3 km. (d) 6.79 km.")
    a(11, all(near(mean(lambda t: 12 * t - 3 * t * t, 0, x), 6 * x - x * x) for x in (1, 2.5, 4)) and close((64 + 7.5) / 11, 6.5), says="(b) where f = A. (c) f = 12x − 3x². (d) 7.5.")
    a(12, near(mean(lambda x: (x * x + (1 - x) ** 2) / 2, 0, 1), 1 / 3) and near(mean(lambda x: (x**3 + (1 - x) ** 3) / 3, 0, 1), 1 / 6) and _all([(sqrt(1 / 6), "0.408"), (12 * 8 / 15, "6.4"), (12 / sqrt(3), "6.93")]), says="(b) ⅓. (c) ⅙, root 0.408. (d) 6.4 ms; the short way gives 6.93 ms.")
    a(13, close(9810 / 2 / 3, 1635) and close(2400 * 9.81 * 1.5, 35316) and _all([(sqrt(1635 * 1.5**3 / 17658), "0.56"), (sqrt(1635 / 17658), "0.30"), (1.5**3, "3.4"), (1635 * 1.5**3, "5518")]), says="(b) h/3 above the foot. (d) 0.56 m and 0.30 m.")

    people = ((5, 25), (12, 42), (20, 50), (40, 60), (47, 82), (75, 95), (90, 115))
    inside = [sum(p <= t < q for p, q in people) for t in range(120)]
    runs = [7, 16, 15, 30, 6, 10, 9, 20, 15, 14, 8, 10, 20]
    a("paper, seven customers", sum(inside) == 180 == sum(q - p for p, q in people) == sum(runs) and sum(inside[:45]) == 80 and sum(q - p for p, q in people[:4]) == 100 and close(F(7, 120) * F(180, 7), F(3, 2)) and rounds_to(180 / 7, "25.7"), says="7 + 16 + 15 + 30 + 6 + 10 + 9 + 20 + 15 + 14 + 8 + 10 + 20 = 180")
    a("paper, uses", close(170 / 34, 5) and close(500 * 0.2, 100) and close(60 / 40, 1.5), says="Hospital: W = 170/34 = 5 days.")


# ----- 10.13 sums and integrals -----


@page(S + "sums-and-integrals/")
def _(a):
    ln, sqrt, pi, exp, atan = math.log, math.sqrt, math.pi, math.exp, math.atan
    gamma = 0.5772156649
    H = lambda n: sum(1 / k for k in range(1, n + 1))
    add = lambda f, lo, hi: sum(f(k) for k in range(lo, hi + 1))
    near = lambda x, y, tol: abs(x - y) <= tol
    a("opening", _all([(H(136), "5.49"), (H(136) - H(100), "0.31"), (H(10), "2.93")]) and near(H(10), 3, 0.08), says="In the last 36 years you expect 0.31, so less than a third of a record.")
    a("step 2", _all([(ln(137), "4.92"), (1 + ln(136), "5.91"), (H(9), "2.829"), (ln(13.7), "2.617"), (0.1 + ln(13.6), "2.710"), (H(9) + ln(13.7), "5.446"), (H(9) + 0.1 + ln(13.6), "5.539")]) and ln(137) < H(136) < 1 + ln(136), says="Together: between 5.446 and 5.539.")
    a("step 3", _all([(H(10) - ln(10), "0.6264"), (H(100) - ln(100), "0.5822"), (H(1000) - ln(1000), "0.5777")]) and gamma > 0.5, says="0.577216")
    a("step 4", _all([(ln(136), "4.9127"), (1 / 272, "0.0037"), (H(136), "5.4935"), (H(10) - ln(10) - gamma, "0.0492"), (H(100) - ln(100) - gamma, "0.0050")]) and close(4.9127 + 0.5772 + 0.0037, 5.4936), says="4.9127 + 0.5772 + 0.0037 = 5.4936")
    a("step 5", _all([(ln(136.5 / 100.5), "0.306"), (H(136) - H(100), "0.306"), (2 / 3 * (100.5**1.5 - 0.5**1.5), "671.44"), (add(sqrt, 1, 100), "671.46")]), says="The rule gives ⅔($$100.5^{1.5}$$ − $$0.5^{1.5}$$) = 671.44.")
    fact = lambda n: math.lgamma(n + 1)
    st = lambda n: n * ln(n) - n + ln(n) / 2
    a("step 6", math.factorial(10) == 3628800 and _all([(fact(10), "15.1044"), (st(10), "14.1771"), (fact(10) - st(10), "0.927"), (fact(10**6) - st(10**6), "0.919"), (100 * ln(100), "460.517"), (fact(100), "363.739"), (363.739 / 2.3026, "157.97"), (exp(0.919), "2.507"), (sqrt(2 * pi), "2.507")]) and len(str(math.factorial(100))) == 158, says="So 100! has 158 digits.")
    b10 = add(lambda k: 1 / k**2, 1, 10)
    a("step 7", _all([(b10, "1.54977"), (1 / 10.5, "0.09524"), (b10 + 1 / 10.5, "1.64501"), (pi**2 / 6, "1.64493")]) and 1 / (b10 + 1 / 10.5 - pi**2 / 6) > 10000, says="Together 1.64501. The true value is 1.64493.")
    a("step 8", sum(2**k for k in range(13)) == 8191 and _all([(4095 / ln(2), "5908"), (8191 / ln(2), "11817"), ((2**12.5 - 2**-0.5) / ln(2) / 8191, "1.02"), (ln(136.5 / 0.5), "5.61")]), says="The two bounds are 5,908 and 11,817, which is useless.")
    ends = 666 + 5.5 + (0.05 - 0.5) / 12
    a("the end", close(ends, 671.4625) and rounds_to(add(sqrt, 1, 100), "671.4629") and rounds_to(2.928968 - 2.302585 - 0.05 + 1 / 1200, "0.577216"), says="Total: 671.4625. The exact sum is 671.4629.")

    p = 0.678
    air = 1 + (100.5**p - 1.5**p) / p
    a("example 1", _all([(-ln(0.8) / ln(2), "0.322"), (100.5**p, "22.776"), (1.5**p, "1.316"), (air, "32.65"), (add(lambda k: k**-0.322, 1, 100), "32.64"), ((101**p - 1) / p, "32.23"), (1 + (100**p - 1) / p, "33.00"), (200.5**p, "36.378"), ((36.378 - 22.776) / p, "20.06")]) and close(40000 * 32.65, 1306000) and near(40000 * 100**-0.322, 9080, 2) and close(1306000 - 908000, 398000) and near(40000 * 20.06, 802000, 500), says="That makes 40,000 · 32.65 = 1,306,000 hours.")
    a("example 2", _all([(1000 * ln(1000) - 999, "5908.755"), (1001 * ln(1001) - 1000, "5915.664"), (fact(1000), "5912.128"), (fact(1000) / ln(2), "8529.4"), (1 / ln(2), "1.44"), ((10000 - 8530) / 1000, "1.47")]) and near(6907.755 - 1000 + 3.454 + 0.919, 5912.128, 1e-9) and math.ceil(8530 / 8) == 1067, says="So 8,530 bits are needed, or 1,067 bytes.")
    q = lambda lo, hi: 40000 * (1.05**hi - 1.05**lo) / ln(1.05)
    exact = 40000 * (1.05**10 - 1) / 0.05
    a("example 3", near(q(0, 9), 452000, 50) and near(q(-0.5, 9.5), 503200, 50) and near(exact, 503100, 50) and near(q(-0.5, 9.5) - exact, 50, 1) and near(exact - q(0, 9), 51000, 200) and near(40000 * 1.05**9, 62000, 100), says="The bars in the middle miss by 50 tonnes in half a million.")
    long = sum(k**-1.01 for k in range(1, 10**6 + 1))
    million = H(10**6)
    a("mistakes", rounds_to(million, "14.39") and rounds_to(pi**2 / 6, "1.645"), says="The harmonic sum after a million terms is 14.39")

    a(1, _all([(ln(50.5 / 9.5), "1.6707"), ((20.5**4 - 0.5**4) / 4, "44152.5"), (1 / 19.5, "0.05128"), (ln(5.1), "1.629"), (0.1 + ln(5), "1.709"), (H(50) - H(9), "1.6702"), (pi**2 / 6 - add(lambda k: 1 / k**2, 1, 19), "0.05127")]) and sum(k**3 for k in range(1, 21)) == 44100, says="(a) 1.671. (b) 44,152.5 against 44,100. (c) 0.0513. (d) 1.629 and 1.709.")
    a(2, _all([(2 / sqrt(100.5), "0.200"), (1 / ln(100.5), "0.217"), (1 / ln(10**6), "0.07")]) and near(_area(lambda u: 1 / u**2, ln(2), ln(100.5)), 1 / ln(2) - 1 / ln(100.5), 1e-4), says="(a) finite, 0.200. (b) infinite. (c) finite, practically 0. (d) infinite. (e) finite, 0.217. (f) infinite.")
    odd = sum(1 / k for k in range(1, 200, 2))
    a(3, _all([(H(50), "4.4992"), (exp(19.42278) / 1e6, "272.4"), (H(200) - H(100), "0.6907"), (ln(200.5 / 100.5), "0.6907"), (H(200), "5.87803"), (H(100) / 2, "2.59369"), (odd, "3.28434"), (ln(100) / 2, "2.303")]), says="(a) 4.4992. (b) About 272 million. (c) 0.6907, and ln 2. (d) 3.2843.")
    five = add(lambda k: 1 / k**3, 1, 5)
    zeta = add(lambda k: 1 / k**3, 1, 3000) + 1 / (2 * 3000.5**2)
    a(4, _all([(five, "1.185662"), (1 / 2 / 5.5**2, "0.016529"), (five + 1 / 2 / 5.5**2, "1.202191"), (zeta, "1.202057"), (five + 1 / 72, "1.19955"), (five + 1 / 50, "1.20566"), (1 / 2 / 61**2, "0.000134")]), says="(a) 1.2022. (b) 1.1995 and 1.2057. (c) About 61.")
    a(5, _all([(add(lambda k: 1 / k**2, 1, 100), "1.63498"), (1 / 100.5, "0.00995"), (b10 + 1 / 10.5 - 1 / 100.5, "1.63506"), (long, "13.4816"), (100 * 10**-0.06, "87.1"), (long + 87.1, "100.6"), ((3**10.5 - 3**-0.5) / ln(3), "93095"), ((3**10.5 - 3**-0.5) / ln(3) / 88573, "1.05")]) and sum(3**k for k in range(11)) == 88573 == (3**11 - 1) // 2 and long / 100.6 < 1 / 7, says="(a) 1.635. (b) About 100.6. (c) 88,573. (d) 0.")
    speeds = (74, 78, 89, 57, 79, 93, 95, 51, 79, 77, 70, 98)
    a(6, rounds_to(H(200), "5.878") and rounds_to(ln(2), "0.69") and close(sum(range(1, 201)) / 200, 100.5) and sum(v < min(speeds[:k], default=999) for k, v in enumerate(speeds)) == 3, says="(b) 5.9. (c) 0.69. (d) 100.5.")
    row = lambda n: 2 * sum((-1) ** (k + 1) / k for k in range(1, n + 1))
    a(7, _all([(2 * ln(2), "1.386"), (row(10), "1.291"), (row(11), "1.473"), ((row(10) + row(11)) / 2, "1.382"), (1.386 * 5.11, "7.08"), (2 * million, "28.8")]) and near(row(12) / 2, H(12) - H(6), 1e-12) and rounds_to(8.988e9 * 1.602e-19 / 0.282e-9, "5.11"), says="(b) 1.386. (c) The mean of both, 1.382. (d) 7.08 eV.")
    top = lambda h: 1 / h**2 + 2 * add(lambda k: 1 / (h * h + k * k), 1, 5) + 2 / h * (pi / 2 - atan(5.5 / h))
    gap = lambda h: 2 * add(lambda k: 1 / (h * h + (k + 0.5) ** 2), 0, 4) + 2 / h * (pi / 2 - atan(5 / h))
    a(8, _all([(top(1), "3.154"), (gap(1), "3.131"), (top(0.5), "6.852"), (gap(0.5), "5.764"), ((top(0.5) - gap(0.5)) / 2 / pi, "0.17"), ((top(1) - gap(1)) / pi, "0.007"), (1000 / 60, "16.7")]) and gap(1) < pi < top(1) and gap(0.5) < 2 * pi < top(0.5), says="(a) π/h. (b) 3.154 and 3.131. (c) 6.852 and 5.764. (d) 10 mm no, 17 mm yes.")
    turn = lambda n: sum(atan(1 / sqrt(k)) for k in range(1, n + 1))
    br = lambda x: 2 * sqrt(x) + 2 / 3 / sqrt(x)
    a(9, _all([(turn(5), "2.8087"), (math.degrees(turn(5)), "160.92"), (br(5.5), "4.9747"), (br(16.5), "8.2882"), (br(17.5), "8.5260"), (turn(5) + br(16.5) - br(5.5), "6.122"), (turn(5) + br(17.5) - br(5.5), "6.360"), (turn(16), "6.129"), (turn(17), "6.367"), (32.5**2, "1056")]) and turn(16) < 2 * pi < turn(17) and turn(1054) < 20 * pi < turn(1055), says="(b) 16. (c) About 1,056; radius 3.25 m. (d) 31.4 cm.")
    r = lambda n: add(lambda k: 1 / sqrt(k), 1, n)
    s = 5 + sqrt(25 - 7.3)
    a(10, _all([(r(4), "2.7845"), (r(4) - 4.25, "-1.466"), (r(10**5) - 2 * sqrt(10**5) - 1 / 2 / sqrt(10**5), "-1.460"), (r(25), "8.64"), (s, "9.21"), (s * s, "85"), (300 * r(25) * 15 / 25, "1555")]) and close(300 * 8.64, 2592) and close(2592 * 15 - 22500, 16380) and 4500 * r(85) - 900 * 85 > 0 > 4500 * r(86) - 900 * 86, says="(a) 25. (b) −1.466. (c) 2,592 customers, 16,380 dollars.")
    a(11, _all([(exp(9.4228) / 1440, "8.6"), (exp(4.4228), "83"), (exp(20 - gamma) / 60 / 24 / 365.25, "518"), (exp(10), "22026")]) and H(12366) < 10 < H(12367) and near(exp(9.4228), 12367, 1) and close(sum(0.1 / 2**k for k in range(60)), 0.2), says="(b) Yes, after 12,367 minutes. (c) After 83 minutes. (d) 518 years.")
    marks = lambda n: 2 * sum(n // k for k in range(1, math.isqrt(n) + 1)) - math.isqrt(n) ** 2
    a(12, sum(100 // k for k in range(1, 101)) == marks(100) == 482 and sum(100 // k for k in range(1, 11)) == 291 and marks(10**6) == 13970034 and _all([(H(100), "5.19"), (ln(100) + 2 * gamma - 1, "4.76"), (ln(10**6) + 0.1544, "13.97"), (10 * (ln(10**7) + 0.1544) / (ln(10**6) + 0.1544), "11.6")]), says="(b) 482. (c) About n(ln n + 0.154). (d) 13.97 million; 11.6 times as many.")
    e1 = lambda t: (1 - exp(-t)) / t if t else 1.0
    inner = (1 + 4 * e1(0.25) + 2 * e1(0.5) + 4 * e1(0.75) + e1(1)) / 12
    outer = _rule(lambda t: exp(-t) / t, 1, 30, 3000)
    a(13, _all([(inner, "0.7966"), (outer, "0.2194"), (inner - outer, "0.5772"), (e1(0.25), "0.8848"), (e1(0.5), "0.7869"), (e1(0.75), "0.7035"), (e1(1), "0.6321")]) and near(_rule(lambda x: (1 - (1 - x) ** 7) / x if x else 7, 0, 1, 200), H(7), 1e-6), says="(d) 0.7966 − 0.2194 = 0.5772. (e) ln A + 0.5772.")

    omega = 1 / million
    part = lambda n: add(lambda k: k**-0.75, 1, n)
    a("paper, sizes", _all([(million, "14.393"), (omega, "0.0695"), (H(1000), "7.485"), (H(1000) * omega, "0.52"), (ln(10) * omega, "0.16"), (part(10), "3.760"), (4 * 10.5**0.25, "7.200"), (part(100), "9.22"), (part(10**4), "36.56"), (part(10**4) / part(100), "3.96"), (100**0.25, "3.16"), (math.log10(part(10**4) / part(100)) / 2, "0.299")]), says="In a log-log plot this looks like the slope 0.299 and not 0.25.")
    hit = sum(omega / i * (1 - (1 - omega / i) ** 1000) for i in range(1, 10**6 + 1))
    a("paper, edge", _all([(1000 * omega, "69.5"), (omega * ln(1000 * omega), "0.295"), (omega * ln(1000), "0.480"), (hit, "0.375"), (omega * (ln(1000 * omega) + 2 * gamma), "0.375"), (2 * gamma, "1.154")]), says="The exact sum, added by a machine, is 0.375.")
    a("paper, return", _all([(0.7 ** (1 / 0.36), "0.37"), (0.7 ** (1 / 0.17), "0.12"), (1 - 1 / (pi**2 / 6), "0.39"), (1000 / 1000 / ln(10**6), "0.0724"), (omega, "0.0695")]) and near(sum((omega / i) ** 2 * (1 - omega / i) ** 999 for i in range(1, 10**6 + 1)), 6.95e-5, 5e-8), says="The approximation is 39 per cent too small.")


# ----- 10.14 functions defined by integrals -----


@page(S + "functions-defined-by-integrals/")
def _(a):
    ln, sqrt, pi, exp, cos, sin = math.log, math.sqrt, math.pi, math.exp, math.cos, math.sin
    erf, erfc, gam = math.erf, math.erfc, math.gamma
    near = lambda x, y, tol=1e-4: abs(x - y) <= tol
    simp = lambda f, lo, hi, n=400: _rule(f, lo, hi, n)
    half = sqrt(pi) / 2
    phi = lambda z: (1 + erf(z / sqrt(2))) / 2
    bell = lambda t: exp(-t * t)
    a("step 2", near(simp(lambda t: 1 / t, 3, 6), ln(2)) and near(simp(lambda t: 1 / t, 1, 6), ln(2) + ln(3)), says="So the area from 3 to 6 is L(2).")
    a("step 3", _all([(sqrt(pi), "1.7725"), (half, "0.8862"), (2 / sqrt(pi), "1.128"), (erf(0.25), "0.2763"), (erf(0.5), "0.5205"), (erf(0.75), "0.7112"), (erf(1), "0.8427"), (erf(1.5), "0.9661"), (erf(2), "0.9953"), (erf(3), "0.99998"), (simp(bell, 0, 1), "0.7468"), (0.8862 * 0.8427, "0.7468")]), says="it is 0.8862 · 0.8427 = 0.7468.")
    a("step 4", _all([(phi(1), "0.841"), (phi(2), "0.977")]) and near(simp(lambda x: exp(-((x / 3) ** 2)), 0, 2), half * 3 * erf(2 / 3)), says="So Φ(0) = 0.5, Φ(1) = 0.841 and Φ(2) = 0.977.")
    a("step 6", _all([(half, "0.886"), (gam(1.5), "0.886")]) and close(gam(0.5), sqrt(pi)) and close(gam(4), 6) and near(simp(lambda t: t**2.5 * exp(-3 * t), 0, 20, 4000), gam(3.5) / 3**3.5), says="So ½! = ½√π = 0.886.")
    a("step 8", _all([(exp(-4) / 4, "0.00458"), (half * erfc(2), "0.00415")]) and 1e-8 < erfc(4) < 1e-7, says="At x = 2 the formula says 0.00458, and the true value is 0.00415.")
    newton = lambda u, goal: u - (erf(u) - goal) / (2 / sqrt(pi) * bell(u))
    pipe = newton(0.5, 0.5)
    u1 = 1 / sqrt(6)
    a("example 1", _all([(1.1284 * exp(-0.25), "0.8788"), (pipe, "0.4767"), (sqrt(6), "2.449"), (pipe * sqrt(6), "1.17"), (u1, "0.4082"), (-u1 / 60, "-0.00680"), (20 * 1.1284 * exp(-u1 * u1) * -u1 / 60, "-0.13"), (0.4767 * sqrt(0.2) * 100, "21"), (0.4767 * sqrt(18), "2.02"), (1.5 / sqrt(6), "0.612"), (erf(1.5 / sqrt(6)), "0.6135"), (-10 + 20 * 0.6135, "2.3")]), says="Twice the depth takes *four times* as long.")
    turn = lambda s: s * s / 2000
    x4, y4 = simp(lambda s: cos(turn(s)), 0, 20, 4), simp(lambda s: sin(turn(s)), 0, 20, 4)
    xe, ye = simp(lambda s: cos(turn(s)), 0, 20), simp(lambda s: sin(turn(s)), 0, 20)
    a("example 2", _all([(math.degrees(0.2), "11.46"), (x4, "19.920"), (y4, "1.3295"), (xe, "19.920"), (ye, "1.3295"), (19.92**3 / 6000, "1.3174"), ((ye - 19.92**3 / 6000) * 100, "1.2"), (19.92**2 / 2000, "0.1984"), (math.tan(0.2), "0.2027"), (xe - 50 * sin(0.2), "9.99"), (ye + 50 * cos(0.2), "50.33"), (60 - 2 * math.degrees(0.2), "37.08"), (50 * math.radians(37.08), "32.4")]), says="The centre is at (9.99, 50.33).")
    room = 225 * (1 - exp(-1.5))
    a("example 3", _all([(1 - exp(-1.5), "0.7769"), (room, "174.8"), (room / 200000 * 1e6, "874"), (2 * room, "350"), (room * exp(-0.5), "106")]) and near(simp(lambda s: 450 * exp(-2 * (0.75 - s)), 0, 0.75), room), says="The break removes less than half.")
    a("tables", _all([(erf(1), "0.8427"), (phi(1), "0.8413"), (phi(1) - 0.5, "0.3413")]) and 1 - erf(6) == 0 and erfc(6) > 0, says="If it says 0.8427, it is erf. If it says 0.8413, it is Φ. If it says 0.3413, it is Φ − ½.")

    slope = lambda F, x: (F(x + 1e-4) - F(x - 1e-4)) / 2e-4
    a(1, near(slope(lambda x: simp(bell, 0, x), 0.8), bell(0.8)) and near(slope(lambda x: simp(lambda t: sqrt(1 + t**3), x, 5), 2), -3) and near(slope(lambda x: simp(bell, 0, sqrt(x)), 2), exp(-2) / 2 / sqrt(2)) and near(slope(lambda x: simp(lambda t: 1 / t, x, 3 * x), 2), 0) and near(slope(lambda x: simp(lambda t: (x - t) * cos(t), 0, x), 1.2), sin(1.2)), says="(d) 0. (e) sin x.")
    a(2, _all([(2 * 0.6931 + 1.0986, "2.4848"), (ln(12), "2.4849"), (2 * 1.0986, "2.1972"), (5 * ln(3), "5.4931")]), says="(a) 2.485. (b) 2.197. (c) 1.099. (d) 5.493.")
    a(3, _all([(simp(bell, 0, 0.5), "0.4613"), (simp(bell, -1, 1), "1.4936"), (half * erfc(1), "0.1394"), (simp(lambda t: exp(-4 * t * t), 0, 1), "0.4410"), (simp(lambda t: exp(-t * t / 4), 0, 3), "1.712"), (2 * 0.8862 * 0.9661, "1.7123")]), says="(a) 0.4613. (b) 1.4936. (c) 0.1394. (d) 0.4410. (e) 1.712.")
    a(4, close(gam(6), 120) and rounds_to(gam(3.5), "3.3234") and near(simp(lambda t: t**4 * exp(-2 * t), 0, 25, 4000), 0.75) and near(simp(lambda x: x**3 * bell(x), 0, 8, 4000), 0.5) and close(gam(4), 6), says="(a) 120. (b) 3.323. (c) 0.75. (d) 0.5. (e) 6.")
    g = lambda t: sin(t) / t if t else 1.0
    a(5, _all([(simp(g, 0, pi, 4), "1.852"), (simp(g, pi, 2 * pi, 4), "-0.434"), (simp(g, 0, pi), "1.852"), (simp(g, 0, 2 * pi), "1.418"), (pi / 2, "1.571"), (g(pi / 4), "0.9003"), (g(pi / 2), "0.6366"), (g(3 * pi / 4), "0.3001"), (g(5 * pi / 4), "-0.1801"), (g(3 * pi / 2), "-0.2122"), (g(7 * pi / 4), "-0.1286")]), says="(b) 1.852 and 1.418. (c) −1.852.")
    c = 6 / gam(1.5)
    wind = lambda v: 2 * v / c**2 * exp(-((v / c) ** 2))
    a(6, _all([(c, "6.77"), (gam(2.5), "1.3293"), (c**3 * gam(2.5), "412.5"), (6 / pi, "1.91"), (1 - exp(-((3 / c) ** 2)), "0.178")]) and near(simp(wind, 0, 60, 4000), 1) and near(simp(lambda v: v * wind(v), 0, 60, 4000), 6) and near(simp(lambda v: v**3 * wind(v), 0, 60, 4000), 412.53, 0.01), says="(b) c = 6.77. (c) 412.5, and that is 1.91 times 216.")
    one = newton(1.5, 0.95)
    two = newton(one, 0.95)
    a(7, _all([(15 / 12 / sqrt(2), "0.884"), (erf(15 / 12 / sqrt(2)), "0.789"), (50 * erfc(15 / 12 / sqrt(2)), "10.6"), (one, "1.365"), (erf(one), "0.9464"), (985 + 1.386 * 12 * sqrt(2), "1008.5"), (985 + 1.386 * 6 * sqrt(2), "996.8"), (1.386 * sqrt(2), "1.96")]) and near(two, 1.386, 1e-3) and close(8.5 * 3, 25.5) and near(25.5 * 1500, 38000, 500), says="(a) No, 10.6 per cent are too light. (b) 1,008.5 g. (c) 25.5 tonnes, 38,000 dollars. (d) 1,000 g.")
    tail = lambda u: exp(-u * u) / (2 * u * sqrt(pi))
    a(8, _all([(50 * erfc(sqrt(2)), "2.3"), (1 / 0.0228, "44"), (tail(sqrt(12.5)) * 1e7, "3.0"), (erfc(sqrt(12.5)) / 2 * 1e7, "2.87"), (tail(4) * 1e9, "7.9"), (tail(4.3) * 1e10, "6.1"), (tail(4.24) * 1e9, "1.04"), (1 / 4.245 / sqrt(2), "0.167"), (exp(5.5), "245")]) and 270 < erfc(sqrt(12.5)) / 2 / 1e-9 < 300, says="(a) 2.3 per cent. (b) 3 · 10⁻⁷. (c) σ = 0.167. (d) 17 per cent less noise, almost 300 times fewer mistakes.")
    lx = ln(10**6)
    li = simp(lambda s: exp(s) / s, ln(2), lx, 4000)
    prime = lambda n: n % 2 and all(n % d for d in range(3, math.isqrt(n) + 1, 2))
    a(9, _all([(lx, "13.8155"), (10**6 / lx, "72382"), (1 / lx, "0.07238"), (2 / lx**2, "0.01048"), (6 / lx**3, "0.00228"), (li, "78627")]) and near(72382 * 1.08514, 78545, 1) and sum(1 for n in range(10**6, 10**6 + 1000) if prime(n)) == 75, says="(c) About 78,545. (d) About 72.")
    risk = lambda n: 1 - exp(-1.5) * sum(1.5**k / math.factorial(k) for k in range(n))
    a(10, _all([(risk(3), "0.191"), (risk(4), "0.066"), (risk(5), "0.019"), (exp(1.5), "4.4817")]) and near(simp(lambda x: x * x * exp(-x) / 2, 0, 1.5), risk(3)), says="(b) 19 per cent. (c) Four.")
    log_quotient = lambda p: lambda x: 0.0 if x == 0 else float(p) if x == 1 else (x**p - 1) / ln(x)
    q = log_quotient(1)
    a(11, _all([(q(0.25), "0.5410"), (q(0.5), "0.7213"), (q(0.75), "0.8690"), (simp(q, 0, 1, 4), "0.674")]) and near(simp(q, 0, 1, 20000), ln(2)) and near(simp(log_quotient(3), 0, 1, 20000), ln(4)), says="(b) ln(a + 1), so ln 2. (c) 0.674.")
    gamma = 0.5772156649
    dig = lambda x: slope(math.lgamma, x)
    a(12, near(dig(1), -gamma) and near(dig(2) * gam(2), 0.4228) and near(dig(11), 2.3518) and _all([(gam(1.4616), "0.8856"), (ln(10.5), "2.3514")]) and near(dig(1.4616), 0), says="(b) −0.5772. (c) 0.4228.")
    first = exp(-4) / 4
    terms = [1, -1 / 8, 3 / 64, -15 / 512, 105 / 16 / 256, -945 / 32 / 1024]
    a(13, _all([(first, "0.0045789"), (0.875 * first, "0.0040065"), (half * erfc(2), "0.0041455"), (exp(-25) / 10 * 1e12, "1.3888"), (0.98 * exp(-25) / 10 * 1e12, "1.3610"), (half * erfc(2) / first, "0.905"), (terms[2], "0.0469"), (terms[3], "-0.0293"), (terms[4], "0.0256"), (terms[5], "-0.0288")]) and 0.875 * first < half * erfc(2) < first and 0.98 * exp(-25) / 10 < half * erfc(5) < exp(-25) / 10, says="(c) 0.00401 and 0.00458; 1.361 · 10⁻¹² and 1.389 · 10⁻¹².")

    den = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
    ge = lambda x: x * phi(x)
    xs = [k / 100 for k in range(-600, 1)]
    ta = lambda k: max(abs(x * (1 + math.tanh(sqrt(2 / pi) * (x + k * x**3))) / 2 - ge(x)) for x in xs)
    sig = lambda x: x / (1 + exp(-1.702 * x))
    a("paper", _all([(ge(1), "0.841"), (ge(-1), "-0.159"), (ge(-3), "-0.004"), (phi(sqrt(2)), "0.9214"), (den(sqrt(2)), "0.1468"), (phi(sqrt(2)) + sqrt(2) * den(sqrt(2)), "1.129"), (sig(-3), "-0.0181"), (max(abs(sig(x) - ge(x)) for x in xs), "0.020"), (max(abs(sig(x) / x - phi(x)) for x in xs if x), "0.0095"), (ta(0.044715), "0.00047"), (ta(2 / 3 / pi - 1 / 6), "0.00075")]), says="At √2 it is 0.9214 + 1.4142 · 0.1468 = 1.129.")
    g0 = phi(-0.75) - 0.75 * den(0.75)
    a("paper, work", _all([(phi(-0.75), "0.2266"), (den(0.75), "0.3011"), (g0, "0.0008"), (1.4375 * 0.3011, "0.4328"), (-0.75 - g0 / (1.4375 * den(0.75)), "-0.752"), (ge(-0.752), "-0.170"), (2 / 3 / pi - 1 / 6, "0.0455"), (1 / sqrt(2 * pi), "0.3989")]), says="Newton: x = −0.75 − 0.0008/0.4328 = −0.752.")


# ----- 10.15 first differential equations -----


@page(S + "first-differential-equations/")
def _(a):
    ln, sqrt, exp, atan, sin, pi = math.log, math.sqrt, math.exp, math.atan, math.sin, math.pi
    near = lambda x, y, tol=1e-4: abs(x - y) <= tol
    simp = lambda f, lo, hi, n=400: _rule(f, lo, hi, n)

    def walk(rule, y, end, n=2000, t=0.0):
        h = (end - t) / n
        for _k in range(n):
            k1 = rule(t, y)
            k2 = rule(t + h / 2, y + h / 2 * k1)
            k3 = rule(t + h / 2, y + h / 2 * k2)
            y += h / 6 * (k1 + 2 * k2 + 2 * k3 + rule(t + h, y + h * k3))
            t += h
        return y

    a("step 2", _all([(4 * 5.298, "21.2"), (4 * ln(200), "21.19"), (4 * ln(200) / 2 / pi, "3.4"), (4 * ln(2), "2.77"), (exp(-2 * pi) * 20000, "37")]) and near(walk(lambda t, y: 0.25 * y, 100, 4 * ln(200)), 20000, 0.01), says="So θ = 4 · 5.298 = 21.2 radians, and that is 3.4 turns.")
    a("step 4", _all([(1 - exp(-1), "0.63"), (1 - exp(-3), "0.95"), (1 - exp(-5), "0.993")]) and near(walk(lambda t, y: 450 - 2 * y, 0, 5), 225, 0.02), says="The level is 225 litres and the time constant half an hour.")
    know = lambda t, k: k / (1 + (k - 1) * exp(-t))
    a("step 5", _all([(ln(999), "6.9"), (know(5, 1000), "129"), (know(7, 1000), "523"), (know(9, 1000), "890"), (know(3, 1000), "19.71"), (know(3, 10000), "20.05")]) and near(walk(lambda t, y: y * (1 - y / 1000), 1, 7), know(7, 1000), 1e-3), says="On day 3 it is only 20 people, on day 5 it is 129, on day 7 it is 523 and on day 9 it is 890.")
    five = [(lambda y: 1 / y, lambda t: sqrt(1 + 2 * t)), (lambda y: 1.0, lambda t: 1 + t), (lambda y: sqrt(y), lambda t: (1 + t / 2) ** 2), (lambda y: y, exp), (lambda y: y * y, lambda t: 1 / (1 - t))]
    a("step 6", all(near(walk(lambda t, y, f=f: f(y), 1, 0.8), g(0.8), 1e-6) for f, g in five), says="All start at height 1 with slope 1")
    y, rows = 1.0, []
    for k in range(5):
        y += 0.2 * (0.2 * k - y)
        rows.append(y)
    miss = lambda n: 2 * exp(-1) - 2 * (1 - 1 / n) ** n
    a("step 8", _all([(rows[0], "0.8"), (rows[1], "0.68"), (rows[2], "0.624"), (rows[3], "0.6192"), (rows[4], "0.6554"), (2 / math.e, "0.7358"), (miss(5), "0.080"), (miss(10), "0.038"), (miss(100), "0.0037")]), says="We are 0.080 too low. With ten steps you would be 0.038 too low, with a hundred 0.0037.")
    pool = 25 * ln(4.7 / 1.2)
    halves = lambda n: 50 * n * (1 - (1.2 / 4.7) ** (1 / n))
    a("example 1", _all([(ln(4.7 / 1.2), "1.365"), (pool, "34.1"), (2 * pool, "68.3"), (3.5 / 0.188, "18.6"), (0.3 + 4.7 * exp(-0.04 * 18.6), "2.5"), (3.5 / 4.7 * 100, "74"), (halves(1), "37"), (halves(2), "49"), (halves(4), "58")]) and near(walk(lambda t, y: -0.04 * (y - 0.3), 5, pool), 1.5), says="In this time 68.3 cubic metres run in, more than the whole pool.")
    yeast = [9.6, 71.1, 350.7, 594.8, 655.9]
    odds = lambda k: [ln(v / (k - v)) for v in yeast]
    r = (4.278 + 4.223) / 16
    a("example 2", _all([(odds(665)[k], s) for k, s in enumerate(("-4.223", "-2.123", "0.110", "2.137", "4.278"))]) and _all([(odds(800)[k], s) for k, s in enumerate(("-4.411", "-2.327", "-0.248", "1.064", "1.516"))]) and _all([(r, "0.531"), (4.223 / 0.531, "7.95"), (0.531 * 665 / 4, "88"), (665 / (1 + exp(1.035)), "174.3"), (665 / (1 + exp(-3.215)), "639.3"), (665 / 2, "332")]), says="At hour 8 the data would have voted for the wrong ceiling.")
    root = 0.5 ** (1 / 3)
    c = (1 - root) / 10
    a("example 3", _all([(root, "0.7937"), (c, "0.0206"), ((1 - 20 * c) ** 3, "0.203"), ((1 - 30 * c) ** 3, "0.055"), (1 / c, "48.5"), (10 * math.log2(100), "66"), ((1 - 60 * c) ** 3, "-0.013")]) and (1 - 100 * c) ** 3 < -1 and near(walk(lambda t, m: -3 * c * abs(m) ** (2 / 3), 1, 20), (1 - 20 * c) ** 3, 1e-6), says="And after 48.5 minutes the tablet is *gone*.")
    a("wrong", _all([(20000 / exp(0.25 * 7 * pi), "82"), (20000 / exp(0.15 * 7 * pi), "739")]), says="With three and a half turns the hand must now hold not 82 but 739 newtons, nine times as much.")

    slope = lambda f, t: (f(t + 1e-5) - f(t - 1e-5)) / 2e-5
    a(1, near(slope(lambda t: 3 * exp(-2 * t), 0.7), -6 * exp(-1.4)) and near(slope(lambda t: t * t, -1), -2) and near(slope(sin, 2), -0.416, 1e-3) and near(sqrt(1 - sin(2) ** 2), 0.416, 1e-3), says="(c) only for t ≥ 0.")
    a(2, near(walk(lambda t, y: 2 * t * y, 3, 1), 3 * math.e) and near(walk(lambda t, y: exp(-y), 0, 2), ln(3)) and near(walk(lambda t, y: 1 + y * y, 0, 1), math.tan(1)) and near(walk(lambda t, y: y / t, 4, 3, t=1.0), 12) and near(walk(lambda t, y: t * t / y / y, 2, 2), 16 ** (1 / 3)), says="(c) tan t, until t = π/2.")
    a(3, _all([(4 * (1 - exp(-1.5)), "3.11"), (5 * ln(3.5), "6.26"), (2 * ln(10), "4.61")]) and near(walk(lambda t, y: 0.5 * y - 10, 18, 2 * ln(10)), 0), says="(a) level 4, time constant ⅓, 3.11. (b) level 20, time constant 5, t = 6.26.")
    a(4, _all([(5 * 1.5**4, "25.31"), (sqrt(125), "11.18"), (ln(1.5), "0.405"), (5 * 1.5**3, "16.88")]) and near(walk(lambda t, y: 0.05 * y * y, 5, 3), 20) and near(walk(lambda t, y: 12.5 / y, 5, 3), 10) and near(walk(lambda t, y: -2 * sqrt(y), 100, 4), 36), says="(b) 17, 25.31, infinite, 11.18, 36. (c) At t = 10.")
    birds = lambda t, y: y * (y - 2) * (5 - y)
    a(5, all(near(walk(birds, s, 20, 20000), e, 1e-3) for s, e in ((-1, 0), (1.9, 0), (2.1, 5), (8, 5))), says="(c) To 0, 0, 5 and 5.")
    grown = lambda x: (x * x + 0.165 * x) / 0.0117
    thin = (-0.165 + sqrt(0.0272 + 0.2120)) / 2
    a(6, _all([(grown(0.1), "2.26"), (grown(0.2), "6.24"), (grown(0.2) - grown(0.1), "3.97"), (thin, "0.162"), ((0.04 + 0.0452) / 0.287 * 60, "17.8"), (0.0117 / 0.165, "0.071")]) and near(walk(lambda t, x: 0.0117 / (0.165 + 2 * x), 0, grown(0.2)), 0.2), says="(c) 2.26 hours and 3.97 hours. (d) 0.162 micrometres. (e) 17.8 minutes.")
    s = sqrt(1000)
    fall = lambda lo, hi: simp(lambda y: 1 / (22 - 0.4 * y + 0.002 * y * y), lo, hi)
    a(7, _all([(100 - s, "68.4"), (100 + s, "131.6"), (500 / s * 2 * atan(100 / s), "40"), (fall(50, 150), "31.8"), (fall(0, 50), "4")]) and near(fall(0, 200), 39.988, 1e-3) and near(walk(lambda t, y: 0.4 * y * (1 - y / 200) - 18, 200, 100), 131.62, 0.01) and near(walk(lambda t, y: 0.4 * y * (1 - y / 200) - 0.2 * y, 200, 100), 100, 0.01), says="(c) 40 years. (d) 31.8 years; almost nothing. (e) Level 100, catch 20")
    back = lambda d8, d10: (ln(d8 / d10) / 2, ln(38 / d8) / (ln(d8 / d10) / 2))
    a(8, _all([(back(29, 27)[0], "0.0357"), (back(29, 27)[1], "7.6"), (back(29.1, 26.9)[0], "0.0393"), (back(29.1, 26.9)[1], "6.8"), (back(28.9, 27.1)[0], "0.0322"), (back(28.9, 27.1)[1], "8.5")]), says="(a) k = 0.0357 per hour. (b) At about 0:25.")
    power = 0.03417 / 0.0065
    a(9, _all([(288 / 0.03417, "8428"), (power, "5.257"), (1013 * 0.9323**5.257, "701"), (1013 * exp(-3000 / 8430), "710")]) and near(3000 * 265 / 288, 2760, 1) and near(walk(lambda h, p: -0.03417 / (265 - 0.0065 * h) * p, 1013, 3000 * 265 / 288), 1013 * (1 - 0.0065 * 3000 / 288) ** power, 0.01), says="(c) 2,760 metres.")
    a(10, _all([(ln(10), "2.3"), (ln(100), "4.6"), ((100 - 1) / 2, "49.5"), (1 / 1.5 * 2, "1.33")]) and near((10000 - 1) / 2, 5000, 1) and near(walk(lambda t, x: -(x**3), 1, 49.5), 0.1), says="(a) 2.3 and 4.6 minutes. (b) 49.5 and 5,000 minutes.")
    y0, y1, y2 = 3.929, 23.192, 91.972
    top = y1 * (y1 * (y0 + y2) - 2 * y0 * y2) / (y1 * y1 - y0 * y2)
    odd = lambda y: y / (top - y)
    rate = ln(odd(y2) / odd(y1)) / 60
    usa = lambda t: top / (1 + (top / y0 - 1) * exp(-rate * (t - 1790)))
    a(11, _all([(top, "197.3"), (y1 * (y0 + y2), "2224.1"), (2 * y0 * y2, "722.7"), (y1 * y1 - y0 * y2, "176.5"), (odd(y1), "0.1332"), (odd(y2), "0.8734"), (rate, "0.03134"), (top / y0 - 1, "49.21"), (usa(1950), "148.7"), (usa(2000), "184.7"), (usa(2020), "190.3"), (1790 + ln(49.21) / 0.03134, "1914")]) and near(usa(1850), y1), says="(c) r = 0.0313; 148.7, 184.7 and 190.3 million.")
    people = lambda t: 218.2 / (2032.3 - t)
    a(12, _all([(1 / 1.65, "0.6061"), (1 / 3.02, "0.3311"), (0.2750 / 60, "0.004583"), (0.3311 / 0.004583, "72"), (1 / 0.004583, "218.2"), (people(1800), "0.94"), (people(2000), "6.76"), (people(2020), "17.7"), (0.4583 * 3.02, "1.4"), (0.4583 * 6.76, "3.1")]), says="(b) About 2032. (c) 0.94, 6.76 and 17.7 billion.")
    hitch = lambda y: 9 * ln((9 + sqrt(81 - y * y)) / y)
    a(13, _all([(9 * ln(10), "20.7"), (9 * ln(30), "30.6"), (hitch(0.3) / 9, "4.094"), (hitch(3) / 9, "1.763"), (hitch(0.3) - hitch(3), "21.0"), (hitch(0.5), "32"), (hitch(0.5) / 9, "3.583"), (exp(5), "148"), (exp(10 / 9), "3")]) and near(simp(lambda s: 9 / sqrt(81 - 9 * exp(-2 * s / 9)), 0, 9 * ln(10)), hitch(0.3) - hitch(3)), says="(b) 20.7 and 30.6 metres. (c) 21.0 metres. (d) 32 metres")

    code = lambda t: 1 / (1 + exp(-1.8 * (t - 11.9)))
    a("paper", _all([(2 * ln(99), "9.19"), (2 * ln(99) / 1.8, "5.1"), (ln(300000) / 1.8, "7.0"), (exp(1.8), "6.0"), (ln(2) / 1.8 * 60, "23"), (0.7 / 1.8, "0.39")]) and near(code(9 + 21 / 60), 0.01, 1e-4) and near(code(14 + 27 / 60), 0.99, 1e-4), says="At 9:21 in the morning one machine in a hundred had it, at 14:27 only one in a hundred did not.")
    a("paper, work", _all([(1.8 * 4.295e9 / 1.08e9, "7.2"), (3600 * 10 * 300000 / 2**32, "2.51"), (ln(150000) / 0.9, "13.2")]), says="takes ln(150,000)/0.9 = 13.2 hours instead of 7.0.")


# ----- Stage 10 mixed practice -----


@page(S + "mixed-practice/")
def _(a):
    exp, ln, sqrt, sin, cos, tan, pi, e = math.exp, math.log, math.sqrt, math.sin, math.cos, math.tan, math.pi, math.e
    atan, inf = math.atan, math.inf

    # 1 charger
    per = 0.75 / 2.4
    slow = _area(lambda s: 0.75 / (150 - 2.4 * (s - 50)), 50, 80)
    a(1, close(slow, per * ln(150 / 78), rel=1e-6) and _all([(30 / 150 * 60, "12"), (slow, "0.204"), (slow * 60, "12.3"), (per * ln(78 / 30) * 60, "17.9"), (22.5 / slow, "110"), (22.5 / 114 * 60, "11.8"), (22.5 / 78 * 60, "17.3"), (per, "0.3125")]), says="(a) 12 minutes. (b) 12.3 minutes. (c) 17.9 minutes; at about 80 per cent. (d) It is the average over the charge and not over the time.")
    # 2 six integrals
    six = [
        (lambda x: x / (x * x + 9), lambda x: ln(x * x + 9) / 2, 0, 4, "0.511"),
        (lambda x: x * x * exp(-x), lambda x: -(x * x + 2 * x + 2) * exp(-x), 0, 2, "0.647"),
        (lambda x: x * x / (x * x + 9), lambda x: x - 3 * atan(x / 3), 0, 3, "0.644"),
        (lambda x: cos(x) ** 3, lambda x: sin(x) - sin(x) ** 3 / 3, 0, pi / 2, "0.667"),
        (lambda x: ln(x) / x**2, lambda x: -(ln(x) + 1) / x, 1, e, "0.264"),
        (lambda x: 1 / (sqrt(x) * (1 + sqrt(x))), lambda x: 2 * ln(1 + sqrt(x)), 1, 9, "1.386"),
    ]
    a(2, all(rounds_to(big(q) - big(p), text) and close(_area(f, p, q), big(q) - big(p), rel=1e-6) for f, big, p, q, text in six), says="(a) 0.511. (b) 0.647. (c) 0.644. (d) ⅔. (e) 0.264. (f) 1.386.")
    # 3 bicycles
    out = lambda t: 20 * (t - 6) if t < 8 else max(40 - 15 * (t - 8), 10)
    back = lambda t: min(max(10 * (t - 7), 0), 30)
    stock, low, when = 60.0, 60.0, 6
    for k in range(6000):
        t = 6 + (k + 0.5) / 1000
        stock += (back(t) - out(t)) / 1000
        if stock < low:
            low, when = stock, 6 + (k + 1) / 1000
    a(3, close(when, 9.2, abs_=0.002) and close(low, 7, abs_=0.01) and close(stock, 55, abs_=0.01) and out(9.2) == back(9.2) == 22 or close(out(9.2), 22) and close(back(9.2), 22) and close(1.2 * 62 / 2, 37.2) and close(2.2 * 22 / 2, 24.2) and 15 + 53 == 68, says="(a) At 9:12, with 7. (b) 55. (c) At eight the number falls fastest. (d) 68.")
    a("3, the whole morning", close(low, 7, abs_=0.01) and close(stock, 55, abs_=0.01) and close(when, 9.2, abs_=0.002), says="60 − 77.2 + 24.2 = 7 bicycles")
    # 4 bow
    pull = [0, 110, 230, 270, 270, 220, 80]
    work = 0.1 / 3 * sum(w * p for w, p in zip((1, 4, 2, 4, 2, 4, 1), pull))
    a(4, close(work, 116) and rounds_to(sqrt(2 * 0.8 * 116 / 0.025), "86") and close(2 * 0.8 * 116 / 0.025, 7424) and close(0.5 * 0.6 * 270, 81) and close(sqrt(2 * 0.8 * 81 / 0.025), 72) and rounds_to(0.1 * (sum(pull) - 40), "114"), says="(a) 116 joules. (b) 86 metres a second. (c) 72 metres a second. (d) A light hold and more energy.")
    # 5 lamp
    part = lambda h, r: 1 - h / sqrt(h * h + r * r)
    ring = lambda h, r: _area(lambda s: h / (4 * pi * (h * h + s * s) ** 1.5) * 2 * pi * s, 0, r)
    a(5, close(ring(2.5, 4), part(2.5, 4) / 2, rel=1e-6) and close(part(2.5, 2.5 * sqrt(3)), 0.5) and close(part(2.5, 2.5 * sqrt(99)), 0.9) and _all([(2.5 * sqrt(3), "4.3"), (2.5 * sqrt(99), "25"), (100 * part(2.5, 2.5), "29"), (100 * part(1.25, 2.5), "55"), (1 - 1 / sqrt(1.01), "0.00496")]), says="(a) ½L(1 − h/√(h² + r²)). (b) L/2. (c) 4.3 and 25 metres. (d) From 29 to 55 per cent.")
    # 6 five mistakes
    a(6, _all([((exp(4) - 1) / 2, "26.8"), ((exp(2) - 1) / 2, "3.19"), (2 * exp(4), "109")]) and close(_area(lambda x: x * exp(x * x), 0, 2), (exp(4) - 1) / 2, rel=1e-6) and close(_area(lambda x: x * x, 0, 3) / 3, 3) and close(_area(lambda x: sin(x) ** 2, 0.2, 1.7), 0.75 - (sin(3.4) - sin(0.4)) / 4, rel=1e-6) and close(_area(lambda x: abs(sin(x)), 0, 2 * pi), 4, rel=1e-5), says="(a) No value. (b) 26.8. (c) 3. (d) x/2 − ¼ sin 2x + C. (e) The integral is 0, the area is 4.")
    # 7 snowplough
    t0 = (sqrt(5) - 1) / 2
    k = 2 / ln((t0 + 1) / t0)
    a(7, close(k * ln((t0 + 2) / (t0 + 1)), 1) and close((t0 + 1) ** 3, t0 * (t0 + 2) ** 2) and _all([(t0, "0.618"), (60 * t0, "37"), (k, "2.078"), (k * ln((t0 + 3) / (t0 + 2)), "0.67"), (2.078 * ln(2.618 / 1.618), "1.000")]), says="(a) k/(T + t). (b) T = 0.618 hours, at 11:23. (c) 670 metres.")
    # 8 hut
    use = 8 / pi
    th = math.asin(1 / pi)
    store = _area(lambda t: 8 * sin(pi * (t - 6) / 12) - use, 6 + th * 12 / pi, 18 - th * 12 / pi)
    a(8, _all([(192 / pi, "61.1"), (use, "2.55"), (use, "2.546"), (th, "0.3239"), (th * 12 / pi, "1.24"), (store, "33.7"), (100 * store / (192 / pi), "55"), (cos(th), "0.9480"), (3.820 * (16 * 0.9480 - 2.546 * 2.494), "33.7"), (14.47 * 2.546, "36.84"), (61.1 * (1 - 0.9480), "3.18"), (12 / pi, "3.820")]) and round(60 * (6 + th * 12 / pi)) == 7 * 60 + 14 and round(60 * (18 - th * 12 / pi)) == 16 * 60 + 46, says="(a) 61.1 kilowatt-hours, 2.55 kilowatts. (b) From 7:14 to 16:46. (c) 33.7 kilowatt-hours. (d) 55 per cent.")
    # 9 coasting
    drag = lambda v: 0.12 + 0.0003 * v * v
    a(9, _all([(_area(lambda v: 1 / drag(v), 0, 30), "164"), (_area(lambda v: v / drag(v), 0, 30), "1964"), (_area(lambda v: 1 / drag(v), 20, 30), "33"), (_area(lambda v: 1 / drag(v), 0, 10), "77"), (atan(1.5), "0.9828"), (atan(0.5), "0.4636"), (1964 / 164, "12")]) and close(0.0003 * 400, 0.12) and close(30 / 0.12, 250), says="(a) 164 seconds. (b) 1,964 metres. (c) 20 metres a second; 33 and 77 seconds. (d) It never stops; it stops after 250 seconds.")
    # 10 four logs
    mid = lambda f, n: sum(f((j + 0.5) / n) for j in range(n)) / n
    logs = [
        (lambda x: exp(-x * x / 2), ("0.85588", "0.85569", "0.85564", "0.85563")),
        (sqrt, ("0.66838", "0.66730", "0.66689", "0.66675")),
        (lambda x: 1 / x, ("4.26651", "4.95935", "5.65242", "6.34554")),
        (lambda x: 2 * pi / (2 + cos(2 * pi * x)), ("3.62758", "3.62760", "3.62760", "3.62760")),
    ]
    a(10, all(rounds_to(mid(f, n), text) for f, row in logs for n, text in zip((10, 20, 40, 80), row)) and rounds_to(0.85569 - 0.00019 / 3, "0.85563") and rounds_to(sqrt(pi / 2) * math.erf(1 / sqrt(2)), "0.855624") and rounds_to(2 * pi / sqrt(3), "3.627599"), says="(a) C, like 1/x. (b) B; it is upright at 0. (c) D. (d) 0.85563, the value of the last line.")
    # 11 which have a value
    half = _area(lambda u: 1 / (1 + u**3), 0, 1, 4000) + _area(lambda w: w / (1 + w**3), 0, 1, 4000)
    a(11, close(half, 2 * pi / (3 * sqrt(3)), rel=1e-6) and rounds_to(2 * half, "2.418") and close(ln(ln(1e10)) - ln(ln(1e1)), ln(10)) and close((sqrt(10001) - sqrt(10000)) / 1e4 * 1e6, 0.5, rel=1e-4), says="(a) Yes. (b) Yes. (c) Yes, 2.418. (d) No. (e) No. (f) Yes.")
    # 12 glasses
    a(12, _all([(8 * 0.5 ** (1 / 2), "5.66"), (8 * 0.5 ** (1 / 3), "6.35"), (100 * (1 - (7 / 8) ** 3), "33")]) and F(1, 2) ** 3 == F(1, 8), says="(a) 4, 5.66 and 6.35 centimetres. (b) An eighth. (c) A third. (d) At (½) to the power 1/(2p + 1) of the height; p = 0.")
    # 13 password
    a(13, close(_area(lambda x: (x**3 * cos(x / 2) + 0.5) * sqrt(max(4 - x * x, 0)), -2, 2, 20000), pi, rel=1e-5) and close(_area(lambda x: 1 / (1 + exp(x)), -1, 1), 1, rel=1e-6) and close(_area(lambda x: sin(x) ** 3 / (sin(x) ** 3 + cos(x) ** 3), 0, pi / 2), pi / 4, rel=1e-6) and _all([(1 / (1 + e), "0.269"), (e / (1 + e), "0.731")]) and int(pi * 10**9) == 3141592653, says="(a) 3141592653. (b) 1. (c) π/4. (d) Pairs of values.")
    # 14 air
    a(14, close(1.2 * 8400, 10080) and rounds_to(10080 * 9.81 / 100, "989") and _all([(8400 * ln(2) / 10, "582"), (100 * (1 - exp(-11000 / 8400)), "73"), (11000 / 8400, "1.310")]) and close(_area(lambda h: h * exp(-h / 8400), 0, 400000, 20000) / _area(lambda h: exp(-h / 8400), 0, 400000, 20000), 8400, rel=1e-4), says="(a) 10,080 kilograms, 98,900 pascals. (b) 8,400 metres. (c) 5,820 metres; 73 per cent. (d) 8,400 metres.")
    # 15 tilted cup
    lying = _area(lambda y: 2.5 * y * 2 * sqrt(max(16 - y * y, 0)), 0, 4, 20000)
    cross = _area(lambda x: 10 / 8 * (16 - x * x), -4, 4)
    a(15, close(lying, cross, rel=1e-5) and close(cross, F(320, 3)) and _all([(80 * pi, "251"), (160 * pi, "503"), (cross, "107"), (200 / (3 * pi), "21")]), says="(a) 251 cubic centimetres. (b) and (c) 107 cubic centimetres. (d) 21 per cent, a good fifth.")
    # 16 pyramid
    vol = 230**2 * 147 / 3
    lift = _area(lambda z: 2600 * 9.81 * z * 230**2 * (1 - z / 147) ** 2, 0, 147)
    steps = sum((230 * (1 - k / 210)) ** 2 * 0.7 for k in range(210))
    a(16, _all([(lift / 1e12, "2.43"), (vol / 1e6, "2.59"), (2.59e6 * 2600 * 9.81 * 36.75 / 1e12, "2.43"), (100 * (steps / vol - 1), "0.7"), (0.5 * 230**2 * 0.7 / 100, "185"), (lift / (6000 * 240000) / 10, "169")]) and close(_area(lambda u: u * (1 - u) ** 2, 0, 0.5) * 12, F(11, 16)), says="(a) 2.43 · 10¹² joules. (b) 7/8 of the stone, 69 per cent of the work. (c) About 1,700. (d) 0.7 per cent.")
    # 17 night market
    seen = lambda x: _area(lambda t: 600 * exp(-((t / 3) ** 2)), x, 2 * x)
    best = max(range(500, 2500), key=lambda j: 1800 * sqrt(pi) / 2 * (math.erf(j / 1500) - math.erf(j / 3000))) / 1000
    a(17, close(best, sqrt(3 * ln(2)), abs_=0.002) and _all([(best, "1.44"), (seen(best), "515"), (seen(1), "465"), (seen(2), "457"), (600 * ln(2), "416"), (math.erf(0.9614), "0.8261"), (math.erf(0.4807), "0.5034"), (1800 * 0.8862 * (0.8261 - 0.5034), "515")]) and round(60 * best) in (86, 87) and round(120 * best) == 173, says="(a) 1.44 hours after sunset. (b) 515. (c) It does not matter. (d) As early as possible; compare f(2x) with half of f(x).")
    # 18 weather station
    one = lambda t: 14 + 6 * cos(pi * (t - 15) / 12)
    two = lambda t: one(t) + 2 * cos(pi * (t - 14) / 6)
    old = lambda f: (f(7) + f(14) + 2 * f(21)) / 4
    ends = lambda f: (max(f(t / 100) for t in range(2400)), min(f(t / 100) for t in range(2400)))
    a(18, _all([(old(one), "14.70"), (old(two), "13.90"), (ends(two)[0], "21.9"), (ends(two)[1], "8.7"), (sum(ends(two)) / 2, "15.3"), (one(14), "19.80"), (two(7), "9.27"), (two(14), "21.80"), (two(21), "12.27")]) and close(one(7), 11) and close(sum(ends(one)) / 2, 14) and all(close(sum(f(t) for t in (1, 7, 13, 19)) / 4, 14) for f in (one, two)) and _all([(f(t), s) for f, row in ((one, ("8.80", "11.00", "19.20", "17.00")), (two, ("10.54", "9.27", "20.93", "15.27"))) for t, s in zip((1, 7, 13, 19), row)]), says="(a) 14; 14.70 and 14. (b) 14; 13.90 and 15.3. (c) 14.00 on both. (d) The change of the rule itself.")
    # 19 water clock
    top = 7.854e-7 * 2.801 / 1.389e-5
    a(19, [(4 - h) ** 2 for h in range(5)] == [16, 9, 4, 1, 0] and _all([(pi * 0.0005**2 * 1e7, "7.854"), (sqrt(2 * 9.81 * 0.4), "2.801"), (0.05 / 3600 * 1e5, "1.389"), (top, "0.158"), (100 * sqrt(top / pi), "22.5"), (100 * sqrt(top / pi) * 0.5**0.25, "18.9"), (2 / 3 * top * 400, "42"), (42 / 28.8, "1.46"), (2 / 3 * 2.2, "1.47")]), says="(a) At 16, 9, 4, 1 and 0 centimetres. (b) y = x⁴, turned. (c) 22.5 and 18.9 centimetres. (d) 42 litres.")
    # 20 capacitor
    a(20, close(100 * 2.7**2, 729) and close(50 * 2.7**2, 364.5) and rounds_to(2 * 50 * 1.35**2, "182") and close(_area(lambda t: exp(-2 * t), 0, 30), 0.5, rel=1e-5), says="(a) CU², 729 joules. (b) ½CU², 364.5 joules. (c) 364.5 joules; not at all. (d) 182 joules; many small steps lose little.")
    # 21 slides
    acc = 9.81 * 2 / sqrt(20)
    first = sqrt(2 * sqrt(8) / (9.81 / sqrt(2)))
    quick = lambda p: (1.034 * (p - sin(p)), 1.034 * (1 - cos(p)))
    a(21, _all([(sqrt(2 * sqrt(20) / acc), "1.43"), (acc, "4.387"), (first, "0.903"), (sqrt(4 * 9.81), "6.264"), (2 / sqrt(4 * 9.81), "0.319"), (first + 2 / sqrt(4 * 9.81), "1.22"), (3.508 * sqrt(1.034 / 9.81), "1.14"), (quick(3.508)[0], "4.00"), (quick(3.508)[1], "2.00"), (100 * (2 * 1.034 - 2), "7")]), says="(a) 1.43 seconds. (b) 1.22 seconds. (c) √(r/g) dφ for each piece; 1.14 seconds. (d) At the start; 1/√y has a finite area.")
    # 22 dimmer
    left = lambda w: 1 - w / pi + sin(2 * w) / (2 * pi)
    a(22, close(2 / pi * _area(lambda x: sin(x) ** 2, 1.1, pi), left(1.1), rel=1e-6) and _all([(left(pi / 4), "0.909"), (left(pi / 2), "0.5"), (left(3 * pi / 4), "0.091"), (left(2), "0.2429"), (2 / pi * sin(2) ** 2, "0.5264"), (0.0071 / 0.5264, "0.013"), (math.degrees(1.987), "113.8"), (left(1.9866), "0.2500"), (100 * (1 - left(pi / 8)), "1.2")]), says="(a) P = 1 − α/π + (sin 2α)/(2π). (b) 0.909, 0.5 and 0.091. (c) 113.8 degrees. (d) In the middle.")
    # 23 random factor
    log = lambda p, q: _area(ln, p, q) / (q - p)
    a(23, _all([(log(0.5, 1.5), "-0.0452"), (exp(-4.52), "0.0109"), (log(0.75, 1.25), "-0.0106"), (exp(-1.06), "0.35"), (ln(0.75) / 2, "-0.144")]), says="(a) 1; the mean stays 1,000. (b) The mean of the logarithm, −0.0452. (c) About 11. (d) A few very large fortunes carry the mean. (e) About 350.")
    # 24 term by term
    term = lambda x, j: (-1) ** j * x ** (2 * j + 1) / math.factorial(j) / (2 * j + 1)
    total = lambda x, n: sum(term(x, j) for j in range(n))
    a(24, _all([(total(1, n), s) for n, s in ((2, "0.66667"), (3, "0.76667"), (4, "0.74286"), (5, "0.74749"), (6, "0.74673"))] + [(term(2, j), s) for j, s in enumerate(("2", "-2.667", "3.2", "-3.048", "2.370", "-1.552", "0.875"))] + [(total(2, 5), "1.856"), (total(2, 6), "0.305"), (total(2, 12), "0.880"), (total(2, 16), "0.8821"), (sqrt(pi) / 2 * math.erf(1), "0.746824"), (sqrt(pi) / 2 * math.erf(2), "0.882081")]), says="(a) 0.74749. (b) In turn above and below. (c) At first the totals jump wildly, then they settle at the same value. (d) That the sum has a value, that it is the function, and that it may be integrated term by term.")


# ----- Stage 10 paper lab -----


@page(S + "paper-lab/")
def _(a):
    exp, ln, sqrt, sin, cos, pi, e = math.exp, math.log, math.sqrt, math.sin, math.cos, math.pi, math.e
    har = lambda n: sum((F(1, j) for j in range(1, n + 1)), F(0))

    # 1 complexions
    row = [7, 38, 11, 0, 9, 2, 20, 4, 4, 5]
    ways = lambda n, p: math.comb(n + p - 1, p)
    a(1, sum(row) == 100 and len(row) == 10 and ways(2, 3) == 4 and ways(3, 2) == 6 and rounds_to(ways(10, 100) / 1e12, "4.263") and rounds_to(ln(ways(10, 100)), "29.08") and math.factorial(9) == 362880, says="(a) Yes. (b) Four; stars and bars. (c) 4.263 · 10¹² and 29.08.")
    # 2 the daring line
    true = lambda n: (math.lgamma(11 * n) - math.lgamma(n) - math.lgamma(10 * n + 1)) / n
    rough = lambda n, p: (n + p) * ln(n + p) - n * ln(n) - p * ln(p)
    a(2, _all([(true(10), "2.9081"), (true(100), "3.2953"), (true(1000), "3.3443"), (true(10000), "3.3502"), (rough(10, 100) / 10, "3.3510"), (rough(10, 100), "33.51"), (110 * ln(110), "517.05"), (10 * ln(10), "23.03"), (100 * ln(100), "460.52"), (1e10 / math.factorial(10), "2756"), (math.lgamma(101), "363.7"), (0.5 * ln(2 * pi * 100 * 110 / 10), "4.42"), (0.5 * ln(1000), "3.45"), (100 * (33.51 / 29.08 - 1), "15")]), says="(a) As a value for N! it is useless. (b) They cancel. (c) 33.51 instead of 29.08. (d) The gap in the whole grows like ½ ln N, so for one resonator it goes to 0.")
    # 3 entropy and energy
    ent = lambda x: (1 + x) * ln(1 + x) - x * ln(x)
    a(3, rounds_to(ent(10), "3.3510") and rounds_to(ln(1.1), "0.0953") and rounds_to(ent(9.9), "3.34142") and rounds_to(ent(10.1), "3.36048") and close(_area(lambda w: 2 * w * ln(1 + 1 / w**2), 1e-9, sqrt(10), 40000), ent(10), rel=1e-5) and close((ent(3.001) - ent(2.999)) / 0.002, ln(4 / 3), rel=1e-5) and close(1 / (exp(ln(1.1)) - 1), 10), says="(a) N{(1 + x) ln(1 + x) − x ln x}. (b) U = ε/($$e^{\\varepsilon/k\\vartheta}$$ − 1). (c) The same function; the bracket is 0 at the lower end. (d) kϑ, and nearly 0.")
    # 4 the letter f
    a(4, close((ln(3.001 / 2) - ln(2.999 / 2)) / 0.002, 1 / 3, rel=1e-5), says='(a) No, f stands for "some function", each time a new one. (b) Into the new ruler, dw = dU/ν. (c) Six.')
    # 5 the whole area
    curve = lambda x: x**3 / (exp(x) - 1)
    whole = _area(curve, 1e-9, 60, 20000)
    a(5, close(whole, pi**4 / 15, rel=1e-6) and close(curve(0.001), 1e-6, rel=1e-3) and 2**4 == 16, says="(a) The four factors give $$\\vartheta^4$$. (b) Yes. (c) Infinite.")
    # 6 layers
    rest = lambda n: _area(lambda x: x**3 * exp(-n * x) / (exp(x) - 1), 1e-9, 60, 20000)
    a(6, all(close(_area(lambda x: x**3 * exp(-n * x), 0, 60, 20000), 6 / n**4, rel=1e-5) and rest(n) < 2 / n**3 for n in (1, 2, 3, 4)) and rounds_to(rest(1), "0.494") and rounds_to(100 * (1 - 1 / 1.0823), "7.6") and rounds_to(6 * 0.0823, "0.494"), says="(a) A geometric series, for x > 0. (b) 6/n⁴. (c) The rest is below 2/n³, so the exchange is allowed. (d) 7.6 per cent.")
    # 7 the tail
    four = sum(1 / j**4 for j in (1, 2, 3, 4))
    a(7, _all([(four, "1.078752"), (1 / (3 * 4.5**3), "0.003658"), (four + 1 / (3 * 4.5**3), "1.082410"), (pi**4 / 90, "1.082323"), (pi**4 / 15, "6.494"), (1 / 81, "0.012346"), (1 / 256, "0.003906")]) and 1 / (3 * 15**3) < 1e-4 < 1 / (3 * 14**3), says="(a) 1.0788. (b) 1.0824. (c) About 15.")
    # 8 the quarter
    a(8, close(_area(lambda f: cos(f) * sin(f), 0, pi / 2), 0.5, rel=1e-6) and close(_area(sin, 0, pi / 2), 1, rel=1e-6) and _all([(373**4 / 1e10, "1.93569"), (273**4 / 1e10, "0.55546"), ((373**4 - 273**4) / 1e10, "1.38023"), (4 * 7.31e5 / (3e10 * (373**4 - 273**4)) * 1e15, "7.062"), (2 / pi, "0.64")]), says="(a) cw. (b) Half. (c) ½. (d) ½ · ½ = ¼. (e) 7.062 · 10⁻¹⁵; it removes the instrument, and by the law of the fourth power.")
    a("8, what the angle would do", 1 - 0.25 / (1 / pi) > 0.2, says="more than a fifth too small")
    # 9 the constants
    big, q = 7.061e-15 * 2.7e31 / (48 * pi * 1.0823), 4.9651 * 0.294 / 3e10
    k, h = 1.1682e15 * 4.866e-11**3, 1.346e-16 * 4.866e-11
    a(9, _all([(48 * pi * 1.0823, "163.21"), (big / 1e15, "1.168"), (q * 1e11, "4.866"), (k * 1e16, "1.346"), (h * 1e27, "6.55"), (8.31e7 / 1.346e-16 / 1e23, "6.17")]), says="(a) 1.168 · 10¹⁵. (b) 4.866 · 10⁻¹¹. (c) k = 1.346 · 10⁻¹⁶ erg per degree, h = 6.55 · 10⁻²⁷ erg seconds. (d) 6.17 · 10²³.")
    # 10 two errors
    sigma = 2 * pi**5 * 1.380649e-23**4 / (15 * 6.62607015e-34**3 * 299792458**2)
    now = sigma * (373**4 - 273**4) / 1e4
    dk, dh = 1.346 / 1.380649 - 1, 6.55 / 6.62607 - 1
    a(10, _all([(now, "0.07826"), (0.0731 / 0.07826, "0.934"), (0.294 / 0.28978, "1.0146"), (-6.6 + 3 * 1.46, "-2.2"), (-6.6 + 4 * 1.46, "-0.8"), (100 * dk, "-2.5"), (100 * dh, "-1.1"), (1.0146**4, "1.0597"), (0.934 * 1.0597, "0.990"), (100 * (1 - 0.934 * 0.9854**4), "12")]), says="(a) −6.6 and +1.5 per cent. (b) About −2.2 and −0.8 per cent. (c) The peak, because of the fourth power; careful, and lucky.")
    # 11 six slips
    a(11, _all([(4.9561 * 0.294 / 3 * 10, "4.857"), (4.9651 * 0.294 / 3 * 10, "4.866"), (1 + 1 / 24 + 1 / 34 + 1 / 44, "1.094"), (7.061e15 / 1e7 / 4.184e6 / 10, "17")]) and 1e45 < 7.061e15 * 2.7e31 / 163.21 < 1e46, says="A: 1/2⁴ and so on. B: $$10^{-15}$$. C: $$\\lambda_m\\theta$$. D: with respect to λ. E: 4.9651, and $$10^{-11}$$.")
    # 12 the figure
    def round_one(cards):
        c = [None] + cards + [99]
        i, j, v, swaps, looks = 1, len(cards) + 1, c[1], 0, 0
        while True:
            i, looks = i + 1, looks + 1
            while c[i] < v:
                i, looks = i + 1, looks + 1
            j, looks = j - 1, looks + 1
            while c[j] > v:
                j, looks = j - 1, looks + 1
            if j < i:
                break
            c[i], c[j], swaps = c[j], c[i], swaps + 1
        c[1], c[j] = c[j], c[1]
        return c[1:-1], j, swaps, looks

    printed, digits = [int(x) for x in "3141592653589743"], [int(x) for x in str(3141592653589793)]
    second = [int(x) for x in "2131339655589794"]
    a(12, round_one(digits) == (second, 6, 3, 17) and sorted(digits) == sorted(second) != sorted(printed) and printed[:14] == digits[:14] and (printed.count(4), printed.count(9), second.count(4), second.count(9)) == (2, 2, 1, 3) and round_one(second[6:])[0] == [7, 6, 5, 5, 5, 8, 4, 9, 9, 9] and round_one([7, 6, 5, 5, 5, 8, 4])[0] == [4, 6, 5, 5, 5, 7, 8], says="(a) One of the two lines is wrong. (b) The fifteenth digit must be 9. (c) 3 exchanges, 17 comparisons. (d) It is not larger than M.")
    # 13 collapse
    f = [F(0)]
    for n in range(1, 60):
        f.append(n + 1 + 2 * sum(f) / n)
    a(13, f[1:4] == [2, 5, F(26, 3)] and all(f[n] == 2 * (n + 1) * (har(n + 1) - 1) for n in range(1, 60)) and rounds_to(float(har(1001)), "7.48647") and rounds_to(2 * 1001 * 6.48647, "12986") and rounds_to(float(2 * 1001 * har(1000) - 4000), "10986"), says="(a) 2, 5 and 26/3. (b) Only $$2F_{N-1}$$. (c) The same expression stands at N and at N − 1. (d) 12,986. (e) No; 2 comparisons more in each of 1,000 rounds.")
    # 14 by parts
    g = [F(j * j + 3, j + 2) for j in range(12)]
    left = lambda lo, hi: sum(g[j - 1] * (F(1, j) - F(1, j + 1)) for j in range(lo, hi + 1))
    right = lambda lo, hi: sum((g[j] - g[j - 1]) * F(1, j + 1) for j in range(lo, hi + 1)) + g[lo - 1] / lo - g[hi] / (hi + 1)
    a(14, left(2, 3) == right(2, 3) and left(4, 11) == right(4, 11), says="(a) Equal. (b) Shift the number. (c) The last two pieces; f was differentiated, the factor 1/k − 1/(k + 1) was a step. (d) ∇f is simpler than f.")
    # 15 the bound
    c = [F(0), F(0)]
    for n in range(2, 200):
        c.append(n - 1 + 2 * sum(c) / n)
    a(15, all(c[n] <= 2 * n * ln(n) + 1e-12 for n in range(1, 200)) and all(sum(2 * j * ln(j) for j in range(1, n)) <= n * n * ln(n) - n * n / 2 + 0.5 for n in range(1, 200)) and close(_area(lambda x: 2 * x * ln(x), 1, 7), 49 * ln(7) - 24, rel=1e-6) and rounds_to(2000 * ln(1000), "13816") and rounds_to(100 * (13816 / 10986 - 1), "26") and rounds_to(4 * ln(2), "2.77"), says="(a) The sum of 2k ln k. (b) n² ln n − ½n² + ½. (c) The bound becomes 2n ln n − 1 + 1/n. (d) For the kind of growth; not for a comparison of programs.")
    # 16 the smooth copy
    s = lambda x: 2 * x * ln(x) - 2.85 * x
    a(16, close(5 * (s(5.001) - s(4.999)) / 0.002 - s(5), 10, rel=1e-6) and rounds_to(2 * 0.5772 - 4, "-2.85") and rounds_to((2000 * ln(1000) - 2846) / 10, "1097"), says="(a) xF′ − F = 2x. (b) 2x ln x + cx. (c) The table. (d) The leading piece is right, the constant stays open.")
    # 17 the best possible
    top = 2 * (10**6 + 1) * 14.3927 - 4e6
    a(17, _all([(2 * ln(2), "1.386"), (top / 1e6, "24.79"), (1e6 * (19.93 - 1.44) / 1e6, "18.49"), (24.79 / 18.49, "1.34"), (10986 / (9966 - 1440), "1.29"), (math.log2(1e6), "19.93"), (1000 * math.log2(1000), "9966"), (sum(1 / j for j in range(1, 10**6 + 1)), "14.3927")]), says="(a) 1.386. (b) By 34 per cent. (c) The next piece is large for every n that occurs in life.")
    # 18 a good cut
    worth = lambda x: -x * ln(x) - (1 - x) * ln(1 - x)
    a(18, close(_area(worth, 1e-9, 1 - 1e-9, 20000), 0.5, rel=1e-5) and close(_area(lambda x: 6 * x * (1 - x) * worth(x), 1e-9, 1 - 1e-9, 20000), F(7, 12), rel=1e-5) and _all([(worth(0.1), "0.3251"), (1 / worth(0.1), "3.08"), (12 / 7, "1.714"), (0.1 * ln(10), "0.2303"), (-0.9 * ln(0.9), "0.0948")]) and close(worth(0.5), ln(2)) and 1 / (har(4) - har(2)) == F(12, 7) and 1 / (har(2) - har(1)) == 2, says="(a) By a · n · h(x). (b) Mean ½, a = 2. (c) a = 1/ln 2, n log₂ n. (d) a = 12/7. (e) a = 3.08; only half as much again.")
    # 19 smallest cases
    rounds = lambda n, m: F(2 * (n + 1), m + 2) - 1
    looks = lambda n, m: (n + 1) * (2 * har(n + 1) - 2 * har(m + 2) + 1)
    swaps = lambda n, m: looks(n, m) / 6 - rounds(n, m) / 2
    orders = [(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]
    a(19, looks(2, 0) == 5 and looks(3, 0) == F(26, 3) and swaps(2, 0) == F(-1, 6) and swaps(2, 1) == 0 and swaps(3, 1) == F(1, 6) and [round_one(list(o))[2] for o in orders] == [0, 0, 0, 1, 0, 0] and rounds_to(float(swaps(1000, 0)), "1664.3") and rounds_to(1001 / 3, "333.7") and rounds_to(1001 / 18, "55.6"), says="(a) Both fit. (b) −1/6, a negative number of exchanges. (c) For N = 1. (d) 0 and 1/6, both right; no, but the condition should be M ≥ 1.")
    # 20 where to stop
    part = lambda m: float(8 * m + 71 - 70 * har(m + 2) + F(270, m + 2) + F(54, 2 * m + 3) - 36 * har(m + 1) / (m + 2)) / 6
    z = (70 + sqrt(4900 + 8640)) / 16
    whole20 = lambda n, m: float(24 * rounds(n, m) + 11 * swaps(n, m) + 4 * looks(n, m) + 3 * (n + 1) * (1 - 2 * har(m + 1) / (m + 2)) + 8 * (n + 1) * F(m * (m - 1), 6 * (m + 2)) + 9 * (F(n + 1, 2 * m + 3) - 1) + 7 * n)
    a(20, min(range(1, 40), key=part) == 9 and _all([(part(9), "-8.477"), (part(5), "-6.729"), (part(20), "-3.299"), (part(1), "5.578"), (z, "11.6"), (8 - 70 / 11.6 - 270 / 11.6**2, "-0.04"), (whole20(1000, 9), "78910"), (100 * 17480 / 1057203, "1.7"), (100 * 51800 / 1057203, "4.9"), (100 * 14069 / 78910, "17.8"), (100 * 140560 / 1057203, "13.3"), (14.055 * 1001, "14069")]) and close(whole20(1000, 9), float(F(35, 3) * 1001 * har(1001) - F(69, 2)) + 1001 * part(9)), says="(a) About 7. (b) z = 11.6, M about 9.6. (c) 1.7 and 4.9 per cent; the minimum is flat. (d) 17.8 ✓ and 13.3, where 14 is printed.")
    # 21 the short form
    a(21, 4 * 2 + F(11, 3) == F(35, 3) and _all([(35 / 3, "11.6667"), (7 - 2 * pi**2 / 3, "0.4203"), (sqrt(7 - 2 * pi**2 / 3), "0.648"), (100 * 648 / 13816, "4.7"), (2e6 * ln(1e6) / 1e6, "27.6"), (100 * 0.648 / 27.6, "2.3"), (35 / 3 * 0.5772157 + part(9), "-1.743")]), says="(a) 8 + 11/3. (b) 0.648; it comes from the sum of 1/k². (c) 4.7 and 2.3 per cent; large piles have little scatter.")
    # code
    a("code, good data", _all([(4 * 7.826e5 / (3e10 * (373**4 - 273**4)) * 2.7e31 / (48 * pi * 1.08241) * (4.9651 * 0.28978 / 3e10) ** 4 * 1e27, "6.616"), (4 * 7.826e5 / (3e10 * (373**4 - 273**4)) * 2.7e31 / (48 * pi * 1.08241) * (4.9651 * 0.28978 / 3e10) ** 3 * 1e16, "1.380")]), says="You get h = 6.616 · 10⁻²⁷ and k = 1.380 · 10⁻¹⁶")
