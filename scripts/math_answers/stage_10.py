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
