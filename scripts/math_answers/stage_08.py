"""Answer checks of Stage 8, Limits and continuity."""

from __future__ import annotations

import math

from . import F, close, page, rounds_to

S = "/math/limits-and-continuity/"


def _all(pairs):
    """True when every (value, shown) pair rounds as shown."""
    return all(rounds_to(value, shown) for value, shown in pairs)


# ----- 8.1 two questions algebra cannot answer -----


def _rate(f, a, h):
    """Average rate of change of f from a to a + h."""
    return (f(a + h) - f(a)) / h


def _stairs(f, a, b, n):
    """(left sum, right sum) with n columns; exact when a and b are fractions."""
    w = (b - a) / n
    y = [f(a + k * w) for k in range(n + 1)]
    return sum(y[:-1]) * w, sum(y[1:]) * w


@page(S + "two-questions-algebra-cannot-answer/")
def _(a):
    car = lambda t: 30 * t - 3 * t * t
    gate = lambda t: 3 * t * t
    hs = [F(1), F(1, 2), F(1, 10), F(1, 100), F(1, 1000)]
    a("after the sign", [_rate(car, F(2), h) for h in hs] == [F(s) for s in ("15", "16.5", "17.7", "17.97", "17.997")] and car(F(2001, 1000)) == F("48.017997"), says="| 0.001 | 48.017997 | 17.997 |")
    a("before the sign", [_rate(car, F(2), -h) for h in hs] == [F(s) for s in ("21", "19.5", "18.3", "18.03", "18.003")] and car(F(1999, 1000)) == F("47.981997"), says="| −0.001 | 47.981997 | 18.003 |")
    a("car", car(2) == 48 and car(5) == 75 and close(18 * 3.6, 64.8) and rounds_to(24 * 3.6, "86") and close(15 * 3.6, 54), says="At the sign it was 18 m/s, which is 64.8 km/h.")
    sums = {n: _stairs(gate, F(0), F(10), n) for n in (5, 10, 20, 100, 1000, 10000)}
    a("stairs", [tuple(map(str, map(float, sums[n]))) for n in (5, 10, 20, 100, 1000)] == [("720.0", "1320.0"), ("855.0", "1155.0"), ("926.25", "1076.25"), ("985.05", "1015.05"), ("998.5005", "1001.5005")] and all(hi - lo == F(3000, n) for n, (lo, hi) in sums.items()), says="| 1000 | 998.5005 | 1001.5005 | 3 |")
    a("stairs, formula", all(sums[n] == (1000 * (1 - F(1, n)) * (1 - F(1, 2 * n)), 1000 * (1 + F(1, n)) * (1 + F(1, 2 * n))) for n in sums) and rounds_to(sums[10000][1], "1000.15"), says="For n = 10,000 the upper sum is already 1000.15.")
    h = F(1, 7)
    a("undo", _rate(lambda t: t**3, F(5), h) == 75 + 15 * h + h * h and gate(5) == 75 and F(30 + 18, 2) * 2 == 48, says="= 75 + 15h + h^2$$")
    A, B, C, t = F(-3), F(7, 2), F(4), F(9, 4)
    a("rule for a square", _rate(lambda x: A * x * x + B * x + C, t, h) == 2 * A * t + B + A * h, says="= 2at + b + ah \\end{aligned}$$")
    k, T, n = F(2, 3), F(5, 2), 13
    a("area rule", _stairs(lambda x: k * x * x, F(0), T, n)[1] == k * T**3 / 3 * (1 + F(1, n)) * (1 + F(1, 2 * n)), says="A(T) = \\frac{kT^3}{3}$$")
    # examples
    train = lambda x: F(35, 100) * x * x
    a("train", _rate(train, F(20), F(1, 100)) == F("14.0035") and _all(((25 / 0.7, "35.7"), (0.35 * 35.71**2, "446"), (14 * 3.6, "50.4"))) and train(20) == 140 == F(1, 2) * 20 * 14, says="It reaches 90 km/h after 35.7 seconds and 446 metres.")
    arch = lambda x: 3 - F(3, 4) * x * x
    left, right = _stairs(arch, F(0), F(2), 4)
    a("arch", (left, right) == (F("4.6875"), F("3.1875")) and all(_stairs(arch, F(0), F(2), m)[1] == 6 - (1 + F(1, m)) * (2 + F(1, m)) for m in (4, 9)) and 6 - F(3, 4) * 8 / 3 == 4, says="Doubled, the window has more than 6.375 and less than 9.375 square metres.")
    mm = lambda ms: round((4 * (ms / 1000) ** 2 + 3 * ms / 1000) * 1000)  # the sled: speed 3 + 8t
    list_ = {637: 3534, 687: 3949, 717: 4207, 727: 4295, 736: 4375, 737: 4384, 738: 4393, 739: 4401, 742: 4428, 747: 4473, 757: 4563, 837: 5313}
    a("sensor list", all(mm(k) == v for k, v in list_.items()) and [mm(737 + d) - mm(737) for d in (100, 20, 10, 5, 2, 1)] == [929, 179, 89, 44, 17, 9], says="| 2 | 17 | 8.50 |")
    best = math.sqrt(0.001 / 4)
    a("sensor", rounds_to(best, "0.0158") and rounds_to(4 * best + 0.001 / best, "0.126") and close((5313 - 3534) / 200, 8.895) and abs(3 + 8 * 0.737 - 8.895) < 0.005, says="**Answer:** 8.895 m/s, with an error of at most 0.005 m/s")
    # the problems
    a(1, _rate(lambda x: x * x, F(3), h) == 6 + h and _rate(lambda x: 1 / x, F(2), h) == -1 / (2 * (2 + h)) and close(_rate(math.sqrt, 4, 0.3), 1 / (math.sqrt(4.3) + 2)) and rounds_to(_rate(lambda x: 1 / x, 2, 0.01), "-0.24876") and rounds_to(_rate(math.sqrt, 4, 0.01), "0.249844"), says="(a) 6. (b) 5. (c) $$-\\tfrac14$$. (d) $$\\tfrac14$$.")
    line = lambda x: x
    a(2, _stairs(line, F(0), F(4), 8) == (7, 9) and all(_stairs(line, F(0), F(4), m) == (8 * (1 - F(1, m)), 8 * (1 + F(1, m))) for m in (3, 50)) and F(16, 1600) == F(1, 100), says="(a) 7 and 9. (b) $$8\\left(1 - \\tfrac1n\\right)$$ and $$8\\left(1 + \\tfrac1n\\right)$$. (c) 8. (d) More than 1600.")
    a.words(3)
    p, q = F(5, 3), F(11, 4)
    a(4, car(1) == 27 and car(3) == 63 and _rate(lambda x: A * x * x + B * x + C, p, q - p) == A * (p + q) + B and (27 - 1) / 2 == 13 and 3 * 2**2 == 12, says="(a) Both are 18 m/s. (b) Both sides are $$a(p + q) + b$$. (c) No: 13 against 12.")
    fall = math.sqrt(1.6 / 0.81)
    a(5, _all(((fall, "1.405"), (fall, "1.41"), (1.62 * fall, "2.28"), (1 / math.sqrt(4.9), "0.45175"), (9.8 / math.sqrt(4.9), "4.427"), (9.8 / math.sqrt(4.9) / 1.62, "2.733"), (0.81 * (9.8 / math.sqrt(4.9) / 1.62) ** 2, "6.05"), (9.8 / 1.62, "6.05"))), says="(a) 1.62 m/s. (b) 1.41 s and 2.28 m/s. (c) From 6.05 m.")
    flow = [40, 52, 75, 110, 150]
    a(6, sum(flow[:-1]) * 3600 == 997200 and sum(flow[1:]) * 3600 == 1393200 and 110 * 3600 == 396000 and int(12000 / 110) == 109 and int(24000 / 110) == 218, says="(a) Between 997,200 and 1,393,200 m³. (b) 396,000 m³. (c) Every 109 seconds or more often, or every 218 seconds with the value halfway. (d) Nothing certain.")
    inner, outer = (lambda n: n / 2 * math.sin(2 * math.pi / n)), (lambda n: n * math.tan(math.pi / n))
    a(7, _all(((inner(6), "2.5981"), (outer(6), "3.4641"), (inner(12), "3.0000"), (outer(12), "3.2154"), (inner(96), "3.1394"), (outer(96), "3.1427"))), says="(a) As shown. (b) The circle has between 2.5981 and 3.4641, then between 3.0000 and 3.2154, then between 3.1394 and 3.1427. (c) π.")
    up, down = (lambda t: F("4.41") * (t - F(3, 5)) - F("4.9") * (t - F(3, 5)) ** 2), (lambda t: F("1.764") - F("4.9") * t * t)
    d = F(1, 9)
    a(8, down(F(3, 5)) == 0 == up(F(3, 5)) and _rate(down, F(3, 5), -d) == F("-5.88") + F("4.9") * d and _rate(up, F(3, 5), d) == F("4.41") - F("4.9") * d and F("4.41") / F("5.88") == F(3, 4), says="(a) −5.88 m/s. (b) 4.41 m/s. (c) It has none: the two sides disagree.")
    bath = lambda t: 150 * (1 - F(t) / 10) ** 2
    a(9, bath(3) == 150 - 90 + F(3, 2) * 9 and -30 + 3 * 4 == -18 and bath(5) == F("37.5") and 30 - 3 * F(20, 3) == 10 and F(1, 2) * 10 * 30 == 150, says="(a) 18 litres per minute. (b) No, three quarters are gone. (c) After 6 minutes and 40 seconds. (d) 150 litres.")
    a(10, car(F(5, 2)) - car(2) == F("8.25") and car(F(7, 4)) == F("43.3125") and car(F(9, 4)) == F("52.3125"), says='The speed was 18 m/s. Ada and Dora give averages of other stretches, Ben the speed at another moment, and Cem takes "the formula is silent" for "there is no speed".')
    cube = _stairs(lambda x: x**3, F(0), F(2), 10)
    x = F(3, 7)
    a(11, cube == (F("3.24"), F("4.84")) and _rate(lambda x: x**4, x, h) == 4 * x**3 + 6 * x * x * h + 4 * x * h * h + h**3, says="(a) $$\\tfrac{T^4}{4}$$. (b) $$4x^3$$. (c) The rate is $$n\\,x^{n-1}$$ and the area $$\\tfrac{T^{n+1}}{n+1}$$. Stages 9 and 10 prove both.")
    a(12, rounds_to((5.1**3 - 125) / 0.1, "76.51") and close(3 * 5.1**2, 78.03) and 75 < 76.51 < 78.03, says="(a) Between $$h\\,f(T)$$ and $$h\\,f(T + h)$$. (b) It lies between f(T) and f(T + h). (c) That f does not jump at T. (d) It has a corner: slope 20 on the left, 50 on the right.")
    a(13, all(2 * m * F(1, m) == 2 and m * F(1, 2) * F(1, m) ** 2 == F(1, 2 * m) for m in (2, 6, 24)) and rounds_to(1 / 48, "0.021"), says="(a) 2 for every n, so the limit is 2. (b) $$\\sqrt2$$. Points that come close do not make lengths that come close. (c) $$\\tfrac{1}{2n}$$, with the limit 0. (d) The area was held between two walls whose gap goes to 0, and the length is not.")
    # the paper
    x, o = F(7, 3), F(1, 5)
    a("Berkeley", (x + o) ** 2 - x * x == 2 * x * o + o * o and x * x - (x - o) ** 2 == 2 * x * o - o * o and F(1, 2) * o * (2 * (x + o) - 2 * x) == o * o, says="2x - o \\le y \\le 2x + o")
