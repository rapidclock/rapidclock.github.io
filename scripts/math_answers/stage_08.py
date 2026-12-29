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


# ----- 8.2 limits from tables and graphs -----


def _pay(r, debt=12000, months=48):
    """The bank's formula for the monthly payment; exact when r is a fraction."""
    grown = (1 + r) ** months
    return r * debt * grown / (grown - 1)


def _pitch(t, d):
    """Pitch of the 700 Hz horn, t seconds after passing, d metres beside the track."""
    s = 25 * t
    return 700 * 343 / (343 + 25 * s / math.hypot(d, s))


def _row(values, digits):
    """A table row as the page prints it, with the true minus sign."""
    return " | ".join(f"{float(v):,.{digits}f}".replace("-", "−") for v in values)


def _loss(alpha, z=4.0):
    """Formula (1) of Barron 2019, with z for the square of x / c."""
    b = abs(alpha - 2)
    return b / alpha * ((z / b + 1) ** (alpha / 2) - 1)


def _guard(alpha, z=4.0, eps=1e-5):
    """The guarded version of the paper's Appendix B."""
    b = abs(alpha - 2) + eps
    d = alpha + eps if alpha >= 0 else alpha - eps
    return b / d * ((z / b + 1) ** (d / 2) - 1)


@page(S + "limits-from-tables-and-graphs/")
def _(a):
    up = [F(s) for s in ("0.01", "0.005", "0.001", "0.0001", "0.00001")]
    a("loan, above", _row([_pay(r) for r in up], 2) == "316.01 | 281.82 | 256.17 | 250.61 | 250.06", says="| payment | 316.01 | 281.82 | 256.17 | 250.61 | 250.06 |")
    a("loan, below", _row([_pay(-r) for r in up], 2) == "193.55 | 220.58 | 243.92 | 249.39 | 249.94", says="| payment | 193.55 | 220.58 | 243.92 | 249.39 | 249.94 |")
    a("loan, distances", _all(((_pay(up[2]) - 250, "6.17"), (_pay(up[3]) - 250, "0.61"), (_pay(up[4]) - 250, "0.06"))) and F(12000, 48) == 250, says="Their distances from 250 are 6.17, then 0.61, then 0.06.")
    a("horn between the rails", _all(((700 * 343 / 318, "755.0"), (700 * 343 / 368, "652.4"))) and all(rounds_to(_pitch(-t, 0), "755.0") and rounds_to(_pitch(t, 0), "652.4") for t in (1, 0.1, 0.01)), says="| pitch in Hz | 755.0 | 755.0 | 755.0 | 652.4 | 652.4 | 652.4 |")
    ts = (-1, -0.1, -0.01, -0.001, 0.001, 0.01, 0.1, 1)
    a("horn 10 m beside", _row([_pitch(t, 10) for t in ts], 1) == "750.8 | 712.6 | 701.3 | 700.1 | 699.9 | 698.7 | 687.8 | 655.6" and _pitch(0, 10) == 700, says="| pitch in Hz | 750.8 | 712.6 | 701.3 | 700.1 | 699.9 | 698.7 | 687.8 | 655.6 |")
    wig = lambda x: math.sin(math.pi / x)
    a("three tables of the sine", all(abs(wig(x)) < 1e-9 for x in (0.1, 0.01, 0.001)) and all(rounds_to(wig(x), "-0.866") for x in (0.3, 0.03, 0.003)) and _all(((wig(0.13), "-0.823"), (wig(0.013), "0.239"), (wig(0.0013), "-0.663"))), says="| 0.001 | 0 | 0.003 | −0.866 | 0.0013 | −0.663 |")
    a("no bound", [1 / F(x) ** 2 for x in ("0.1", "0.01", "0.001")] == [100, 10000, 1000000], says="its values are 100, then 10,000, then 1,000,000")
    # the derivation
    long = lambda r, debt=12000, n=48: debt * (1 + r) ** n / sum((1 + r) ** k for k in range(n))
    a("long formula", all(long(r) == _pay(r) for r in up + [-up[1], F(3, 7)]) and long(F(0)) == 250 and (1 + F(2, 9)) * (F(5) * (1 + F(2, 9)) - 3) - 3 == 5 * (1 + F(2, 9)) ** 2 - 3 * (1 + (1 + F(2, 9))), says="$$P = \\frac{L\\,q^n}{1 + q + q^2 + \\dots + q^{\\,n-1}}$$")
    # examples
    M = lambda b, top=30.0: (top - b) / math.log(top / b)
    a("exchanger table", _row([M(b) for b in (29, 29.9, 29.99, 30.01, 30.1, 31)], 3) == "29.497 | 29.950 | 29.995 | 30.005 | 30.050 | 30.497" and _all(((math.log(30 / 29), "0.033902"), (1 / 0.033902, "29.497"), (M(20), "24.66"))), says="| M | 29.497 | 29.950 | 29.995 | 30.005 | 30.050 | 30.497 |")
    a("exchanger, the two means", _all(((29.5 - M(29), "0.003"), (30.05 - M(30.1), "0.00003"), ((25 - M(20)) / M(20) * 100, "1.4"))) and close(30 - 29.497, 0.503) and close(30.497 - 30, 0.497), says="For b = 20 it gives 25 where the formula gives 24.66, which is 1.4% too much.")
    slab = lambda p: 0 if p <= 125000 else F(p) / 100 if p <= 250000 else 3 * F(p) / 100
    bands = lambda p: 0 if p <= 125000 else F(p - 125000) / 100 if p <= 250000 else 1250 + 3 * F(p - 250000) / 100
    a("duty, the two sides", [slab(p) for p in (126000, 125100, 125001)] == [1260, 1251, F("1250.01")] and slab(125000) == 0 and slab(250000) == 2500 and slab(250001) == F("7500.03"), says="A price of 250,001 pounds costs 7,500.03 pounds of duty")
    a("duty, the house", 250000 + slab(250000) == 252500 and slab(252000) == 7560 and 252000 + 7560 == 259560 and 259560 - 252500 == 7060 and 7060 - 2000 == 5060, says="So the seller gets 2,000 pounds more, and the buyer pays 7,060 pounds more. The 5,060 pounds between them go to the state.")
    a("duty, repaired", bands(125000) == 0 == bands(125001) - F(1, 100) and bands(250000) == 1250 and bands(250001) - bands(250000) == F(3, 100) and bands(252000) == 1310 and all(bands(p + 1) - bands(p) <= F(3, 100) for p in (100000, 125000, 180000, 250000, 300000)), says="Its duty is $$1{,}250 + 0.03 \\cdot 2{,}000 = 1{,}310$$ pounds, where the slab system took 7,560.")
    coarse = [_pitch(t, 1) for t in (-0.25, -0.15, -0.05, 0.05, 0.15, 0.25)]
    a("horn 1 m, coarse", _row(coarse, 1) == "754.3 | 753.0 | 742.2 | 662.3 | 653.9 | 653.0" and close(754.3 - 753.0, 1.3) and close(753.0 - 742.2, 10.8) and rounds_to(742.2 - 662.3, "80") and rounds_to(10.8 / 1.3, "8"), says="| pitch in Hz | 754.3 | 753.0 | 742.2 | 662.3 | 653.9 | 653.0 |")
    a("horn 1 m, fine", _row([_pitch(k / 100, 1) for k in range(-5, 6)], 1) == "742.2 | 738.0 | 732.0 | 723.6 | 712.6 | 700.0 | 687.8 | 677.9 | 670.7 | 665.7 | 662.3", says="| −0.01 | 712.6 | 0.05 | 662.3 |")
    a("horn 1 m, closer", _row([_pitch(t, 1) for t in (-0.01, -0.001, -0.0001, 0.0001, 0.001, 0.01)], 1) == "712.6 | 701.3 | 700.1 | 699.9 | 698.7 | 687.8" and F(2, 25) == F("0.08"), says="| pitch in Hz | 712.6 | 701.3 | 700.1 | 699.9 | 698.7 | 687.8 |")
    # the problems
    line, bend, last = (lambda x: 0.5 + x / 2), (lambda x: 0.5 + 1 / (7 - x)), (lambda x: x - 5)
    a(1, (line(1), line(3), line(5), bend(5), bend(6), last(7), last(8)) == (1, 2, 3, 1, 1.5, 2, 3) and bend(6.999) > 1000, says="Limits: 1 at the place 1, 2 at the place 3, none at 5, 1.5 at 6, none at 7. Values: none, 3.5, 1, 1.5, none.")
    cube = lambda x: (x**3 - 8) / (x - 2)
    a(2, [cube(F(s)) for s in ("2.1", "2.01", "2.001", "1.9", "1.99", "1.999")] == [F(s) for s in ("12.61", "12.0601", "12.006001", "11.41", "11.9401", "11.994001")] and _row([(2**h - 1) / h for h in (0.1, 0.01, 0.001, -0.1, -0.01, -0.001)], 5) == "0.71773 | 0.69556 | 0.69339 | 0.66967 | 0.69075 | 0.69291" and _row([x**x for x in (0.1, 0.01, 0.001, 0.0001, 0.00001)], 5) == "0.79433 | 0.95499 | 0.99312 | 0.99908 | 0.99988" and _all(((1 - 0.79433, "0.206"), (1 - 0.95499, "0.045"), (1 - 0.99312, "0.0069"), (1 - 0.99908, "0.0009"))) and abs(4.5 - 4) / (4.5 - 4) == 1 and abs(3.5 - 4) / (3.5 - 4) == -1, says="(a) 12. (b) About 0.693. (c) 1, from the right. (d) No limit: −1 from the left and 1 from the right.")
    a.words(3)
    sketch = lambda x: 1 / (x - 6) ** 2 - F(1, 4)
    a(4, sketch(F(4)) == 0 and sketch(F("5.99")) > 9000 and sketch(F("6.01")) > 9000 and -1 + F(1, 3) * (4 - 1) == 0, says="A graph such as the one shown. Forced are the heights at which the pieces arrive at 1 and at 4, the two dots, and the way out of the page at 6.")
    lens = lambda g: 50 * F(g) / (F(g) - 50)
    a(5, [lens(g) for g in ("60", "55", "51", "50.1", "49.9", "49", "45", "40")] == [300, 550, 2550, 25050, -24950, -2450, -450, -200] and lens("50.5") == 5050 and lens("50.4") == 6300 and 6300 - 5050 == 1250 and F(1, 60) + F(1, 300) == F(1, 50), says="(a) 300, 550, 2,550, 25,050 and −200, −450, −2,450, −24,950 mm. (b) No limit: without bound upwards from the right and downwards from the left. (c) For g below 50 mm. (d) 5.05 m, and 6.30 m after the bump.")
    end = lambda w: (0.5 / w * math.sin(2 * w), 0.5 / w * (1 - math.cos(2 * w)))
    a(6, _all(((end(1)[0], "0.4546"), (end(1)[1], "0.7081"), (end(0.5)[0], "0.8415"), (end(0.5)[1], "0.4597"), (end(0.1)[0], "0.99335"), (end(0.1)[1], "0.09967"), (end(0.01)[0], "0.999933"), (end(0.01)[1], "0.010000"), (end(0.001)[0], "0.999999"), (end(0.001)[1], "0.001"))) and close(end(-0.1)[0], end(0.1)[0]) and close(end(-0.1)[1], -end(0.1)[1]), says="(a) (0.4546, 0.7081), (0.8415, 0.4597), (0.99335, 0.09967), (0.999933, 0.010000). A negative ω mirrors the path. (b) x goes to 1 and y goes to 0. (c) By up to 1 mm to the side.")
    air = lambda h: 15 - F("6.5") * F(h) if F(h) < 11 else F("-56.5") if F(h) <= 20 else F("-56.5") + (F(h) - 20)
    a(7, air("10.999") == F("-56.4935") and air(11) == F("-56.5") == air(20) and air("20.001") - air(20) == F("0.001") and air("10.9") == F("-55.85") and F("-56.4935") + F("56.5") == F("0.0065") and F("-56.5") + F("65.5") == 9 and 15 - F("6.5") * 11 == F("-56.5"), says="(a) −56.5 from both sides at both joints, no jump. (b) −56.5 and −65.5 at 11, −65.5 and −56.5 at 20: two jumps of 9 degrees. (c) Compare the rule just left and just right of every joint. (d) The rate of change, from −6.5 degrees per kilometre to 0.")
    soft = lambda x: F(x) ** 2 / (F(x) ** 2 + F(1, 10**8))
    a(8, _row([soft(x) for x in ("0.1", "0.01", "0.001")], 6) == "0.999999 | 0.999900 | 0.990099" and soft("0.0001") == F(1, 2) and _all(((soft("0.00001"), "0.009901"), (soft("0.000001"), "0.0001"), (1 - soft("0.001"), "0.009901"))) and F(2, 1000) / F(1, 10**5) == 200, says="The limit at 0 is 0, not 1. The three tested inputs were all far above 0.0001, where the function does its turn, and the growing steps should have been a warning.")
    box = lambda x, lam: (x**lam - 1) / lam
    a(9, _row([box(5, lam) for lam in (1, 0.5, 0.1, 0.01, 0.001, -0.001, -0.01, -0.1)], 4) == "4.0000 | 2.4721 | 1.7462 | 1.6225 | 1.6107 | 1.6081 | 1.5966 | 1.4866" and _all(((5**0.1, "1.17462"), (math.log(5), "1.6094"), ((1.6081 + 1.6107) / 2, "1.6094"), (box(0.2, 0.001), "-1.6081"), (box(0.2, -0.001), "-1.6107"), (math.log(2), "0.693"))), says="(a) 4, 2.4721, 1.7462, 1.6225, 1.6107 and 1.4866, 1.5966, 1.6081. (b) Between 1.6081 and 1.6107, which is ln 5. (c) −1.6081 and −1.6107 enclose ln 0.2 = −1.6094. (d) The case x = 2. The limit is ln x.")
    A, B, C = (lambda k: 9.81 / k * (1 - math.exp(-3 * k))), (lambda k: 9.81 / k * (1 - math.exp(-3 / k))), (lambda k: 9.81 * (1 - math.exp(-3 * k)))
    ks = (1, 0.1, 0.01, 0.001)
    a(10, _row([A(k) for k in ks], 3) == "9.322 | 25.426 | 28.993 | 29.386" and _row([B(k) for k in ks], 1) == "9.3 | 98.1 | 981.0 | 9,810.0" and _row([C(k) for k in ks], 3) == "9.322 | 2.543 | 0.290 | 0.029" and close(9.81 * 3, 29.43), says="(a) A: 9.322, 25.426, 28.993, 29.386. B: 9.322, 98.1, 981, 9,810. C: 9.322, 2.543, 0.290, 0.029. (b) B and C are wrong. A has passed and is not proved. (c) A has the right units, B and C have not.")
    g = lambda x: x * wig(x)
    a(11, all(abs(wig(1 / m)) < 1e-9 for m in (1, 2, 3, 7)) and all(close(wig(2 / (4 * k + 1)), 1) and close(wig(2 / (4 * k + 3)), -1) for k in range(5)) and _row([g(x) for x in (0.3, 0.07, 0.013, 0.0029)], 4) == "−0.2598 | 0.0547 | 0.0031 | 0.0015", says="(a) 0 at $$\\tfrac1m$$, 1 at $$\\tfrac{2}{4k+1}$$, −1 at $$\\tfrac{2}{4k+3}$$. (b) A limit would have to be at least 0.5 and at most −0.5. (c) The limit is 0, because g(x) lies between −x and x.")
    sinc = lambda x: math.sin(x) / x
    a(12, 2 * F("17.85") - F("17.7") == 18 and _all(((_pay(F("0.002")), "262.4417"), (_pay(F("0.001")), "256.1730"), (_pay(F("0.004")), "275.2657"), (sinc(0.2), "0.993347"), (sinc(0.1), "0.998334"), (sinc(0.4), "0.973546"), (0.019801 / 0.004987, "3.97"), ((3.993336 - 0.993347) / 3, "0.999996"), (12.8240 / 6.2687, "2.05"), (0.006653 / 0.001666, "4"))) and 2 * F("256.1730") - F("262.4417") == F("249.9043") and 250 - F("249.9043") == F("0.0957") and 64 < 6.1730 / 0.0957 < 65 and 2 * F("0.998334") - F("0.993347") == F("1.003321") and F("0.993347") - F("0.973546") == F("0.019801") and F("0.998334") - F("0.993347") == F("0.004987") and F("275.2657") - F("262.4417") == F("12.8240") and F("262.4417") - F("256.1730") == F("6.2687"), says="(a) 18 m/s, exact. (b) 249.9043, about 64 times closer than 256.1730. (c) 1.003321, which is worse than the row itself, because the error falls by 4 and not by 2 when x is halved. (d) The error goes with x², and $$\\tfrac{4a - b}{3} = 0.999996$$.")
    a.words(13)
    # the paper
    a("loss near 2", _row([_loss(x) for x in (1.9, 1.99, 1.999, 2.001, 2.01, 2.1)], 4) == "1.7396 | 1.9506 | 1.9927 | 2.0073 | 2.0507 | 2.3031" and _all(((41**0.95, "34.052"), (0.1 / 1.9 * 33.052, "1.7396"), (_loss(1), "1.2361"), (2 - 1.7396, "0.2604"), (2 - 1.9506, "0.0494"), (2 - 1.9927, "0.0073"))) and close(_loss(-2), 1), says="| loss | 1.7396 | 1.9506 | 1.9927 | 2.0073 | 2.0507 | 2.3031 |")
    a("loss near 0", _row([_loss(x) for x in (-0.1, -0.01, -0.001, 0.001, 0.01, 0.1)], 4) == "1.0903 | 1.0978 | 1.0985 | 1.0987 | 1.0995 | 1.1075" and rounds_to(math.log(3), "1.0986"), says="| loss | 1.0903 | 1.0978 | 1.0985 | 1.0987 | 1.0995 | 1.1075 |")
    a("the guard", _all(((_guard(0.0), "1.0986175"), (_guard(-1e-12), "1.0986114"), (math.log(3), "1.0986123"), (_guard(0.0) - _guard(-1e-12), "0.000006"))), says="the guarded formula gives 1.0986175 at α = 0 and 1.0986114 just to the left of it, where the true limit is 1.0986123")
    ln3 = math.log(3)
    a("rates at 0", _row([(_loss(h) - ln3) / h for h in (0.1, 0.01, 0.001)], 4) == "0.0891 | 0.0861 | 0.0858" and _row([(ln3 - _loss(-h)) / h for h in (0.1, 0.01, 0.001)], 4) == "0.0827 | 0.0854 | 0.0857", says="| average rate from −h to 0 | 0.0827 | 0.0854 | 0.0857 |")
    hs = (0.1, 0.01, 0.001, 0.0001, 0.00001)
    a("rates at 2", _row([(2 - _loss(2 - h)) / h for h in hs], 2) == "2.60 | 4.94 | 7.28 | 9.59 | 11.90" and _row([(_loss(2 + h) - 2) / h for h in hs], 2) == "3.03 | 5.07 | 7.31 | 9.60 | 11.90" and _all(((_loss(1.9999), "1.99904054"), (_loss(1.99999), "1.99988101"), (_loss(2.0001), "2.00095993"), (_loss(2.00001), "2.00011900"), ((2 - 1.7396) / 0.1, "2.60"), (math.log(10), "2.3"))), says="| average rate from 2 to 2 + h | 3.03 | 5.07 | 7.31 | 9.60 | 11.90 |")
    a("rates at 2, other errors and the guard", all((z / 2 - _loss(2 - 1e-6, z)) / 1e-6 > (z / 2 - _loss(2 - 1e-3, z)) / 1e-3 + 1.5 * z for z in (0.25, 1.0, 9.0, 100.0)) and all(abs(_guard(2 + s * h) - _guard(2.0)) / h < 13 for h in (1e-2, 1e-4, 1e-6, 1e-8) for s in (-1, 1)), says="for x = 2c the average rates of the guarded formula stay below 13")


# ----- 8.3 computing limits -----


def _plain_energy(v, m=1200.0):
    """Einstein's energy of motion as the textbooks write it, in 16-digit arithmetic."""
    c = 299792458.0
    u = v * v / (c * c)
    return m * c * c * (1 / math.sqrt(1 - u) - 1)


def _small_root(a, stable):
    """The small root of a x^2 + 5x - 3 by formula (4) or by formula (5) of Goldberg 1991."""
    d = math.sqrt(25 + 12 * a)
    return 6 / (5 + d) if stable else (-5 + d) / (2 * a)


@page(S + "computing-limits/")
def _(a):
    c = 299792458.0
    a("Newton", F(1, 2) * 1200 * 30**2 == 540000, says="$$\\tfrac12 \\cdot 1200 \\cdot 30^2 = 540{,}000$$")
    a("the small number", rounds_to(900 / c**2 * 1e18, "10014"), says="0.000 000 000 000 010 014")
    ratio = lambda v: _plain_energy(v) / (0.5 * 1200 * v * v)
    a("opening table", _all(((ratio(3e7), "1.0076"), (ratio(3e6), "1.000075"), (ratio(3e5), "1.00000075"), (ratio(3e4), "1.00000001"), (ratio(3e3), "1.0000006"), (ratio(300.0), "1.000036"), (ratio(30.0), "1.0200"), (ratio(3.0), "4.4347"))), says="| 30 km/s | 1.00000001 | 3 m/s | 4.4347 |")
    a("the computer's joules", rounds_to(_plain_energy(30.0), "550796") and rounds_to(_plain_energy(3.0), "23948") and 0.5 * 1200 * 9 == 5400, says="gives 550,796 joules")
    a("Einstein's true extra", 3.5e-9 < 0.375 * 1200 * 30**4 / c**2 < 4.5e-9, says="four billionths of a joule")
    frac = lambda x: (x * x - x - 6) / (x * x - 9)
    a("step 2", frac(F("3.01")) == F("0.0501") / F("0.0601") and rounds_to(F(501, 601), "0.8336") and rounds_to(F(5, 6), "0.8333") and all(frac(F(x)) == (F(x) + 2) / (F(x) + 3) for x in ("3.5", "2.9", "-1", "7")) and (-3) ** 2 + 3 - 6 == 6, says="$$\\tfrac{0.0501}{0.0601} = 0.8336$$")
    gam = lambda u: (1 / math.sqrt(1 - u) - 1) / u
    a("step 3, the energies", all(close(gam(u), 1 / (math.sqrt(1 - u) * (1 + math.sqrt(1 - u)))) for u in (0.5, 0.1, 0.01)) and abs(gam(1e-4) - 0.5) < 1e-4, says="$$\\lim_{u \\to 0} \\frac{\\gamma - 1}{u} = \\frac{1}{1 \\cdot (1 + 1)} = \\frac12$$")
    a("step 3, two fractions", all((1 / (2 + F(h)) - F(1, 2)) / F(h) == -1 / (2 * (2 + F(h))) for h in ("0.5", "-0.3", "0.01")), says="so the limit is $$-\\tfrac14$$.")
    a("step 5, the family", all(close((1 - math.cos(x)) / x**2, (math.sin(x) / x) ** 2 / (1 + math.cos(x))) and math.cos(x) < math.sin(x) / x < 1 for x in (1.2, 0.3, -0.7)) and abs(math.sin(3e-4) / 1e-4 - 3) < 1e-6 and abs(math.sin(2e-4) / math.sin(5e-4) - 0.4) < 1e-6, says="The first factor goes to 1 and the second to $$\\tfrac12$$, so the limit is $$\\tfrac12$$.")
    # the derivation
    a("two strips", rounds_to(F("3.001") * F("4.0016"), "12.0088") and F("3.001") * F("4.0016") - 12 < F("0.01") and 12 - F("2.999") * F("3.9984") < F("0.01") and F("0.0016") <= F("0.01") / (2 * 3) and F("0.001") <= F("0.01") / (2 * (4 + 1)), says="$$3.001 \\cdot 4.0016 = 12.0088$$")
    # examples
    k = 4 / 3 * math.pi
    exact = k * (3.005**3 - 27)
    a("zinc, the limit", F("3.01") ** 2 + 3 * F("3.01") + 9 == F("27.0901") and _all(((k, "4.18879"), (4.18879 * 27.0901, "113.475"), (36 * math.pi, "113.10"))) and close(k * 27, 4 * math.pi * 9), says="$$4.18879 \\cdot 27.0901 = 113.475$$")
    a("zinc, the layer", F("3.005") ** 2 + 3 * F("3.005") + 9 == F("27.045025") and _all(((113.10 * 0.005, "0.5655"), (4.18879 * 27.045025 * 0.005, "0.5664"), (exact, "0.5664"), (0.5655 * 7.14, "4.04"), (exact * 7.14, "4.04"))) and 590 < exact / (exact - 36 * math.pi * 0.005) < 610, says="$$4.18879 \\cdot 27.045025 \\cdot 0.005 = 0.5664 \\text{ cubic centimetres}$$")
    corr = lambda h, s=30.0: h * h / (s + math.sqrt(s * s - h * h))
    a("tape, three ways", all(abs(30 - math.sqrt(900 - h * h) - corr(h)) < 1e-12 for h in (0.6, 3.0, 6.0, 12.5)) and rounds_to(math.sqrt(899.64), "29.993999") and 30 - F("29.993999") == F("0.006001") and _all(((0.36 / 59.993999, "0.0060006002"), (corr(0.6), "0.0060006001"), (corr(0.6) * 1000, "6.0006"))) and F("0.36") / 60 == F("0.006"), says="$$\\tfrac{0.36}{30 + 29.993999} = \\tfrac{0.36}{59.993999} = 0.0060006002$$")
    a("tape, how far", _all(((math.sqrt(891), "29.849623"), (corr(3.0), "0.150377"), ((corr(3.0) - 0.15) * 1000, "0.38"), (math.sqrt(864), "29.393877"), (corr(6.0), "0.606123"), ((corr(6.0) - 0.6) * 1000, "6.1"), ((corr(6.0) - 0.6) / (corr(3.0) - 0.15), "16"))) and all(corr(h) > h * h / 60 for h in (0.01, 1.0, 10.0, 29.0)), says="It is 6.1 mm short.")
    taus = [F(s) for s in ("0.1", "0.05", "0.025", "0.001")]
    a("hammer", [2 / t for t in taus] == [20, 40, 80, 2000] and [2 * t for t in taus] == [F("0.2"), F("0.1"), F("0.05"), F("0.002")] and all((2 / t) * (2 * t) == 4 and (2 / t) * (2 * t) ** 2 == 8 * t and (2 / t) ** 2 * (2 * t) == 8 / t and (2 / t) / F(1, 2) * t == 4 for t in taus) and F(1, 2) * F(1, 2) * 4**2 == 4, says="| force F in newtons | 20 | 40 | 80 | 2,000 |")
    a("mistakes", _all(((math.sin(0.3) / 0.1, "2.955"), (math.pi / 180, "0.01745"), (math.sin(math.radians(1)), "0.01745"))) and frac(F(4)) == F(6, 7) and F(-4 - 6, -9) == F(10, 9), says="$$\\tfrac{\\sin 0.3}{0.1} = 2.955$$")
    # problems
    e1 = lambda h: (1 / (4 + h) - 0.25) / h
    g1 = lambda x: (x * x - 9) / (x - 3) ** 2
    a(1, 2 * (-1) ** 3 + 1 + 4 == 3 and F(2**2 + 4, 2 + 1) == F(8, 3) and F("4.01") ** 2 - 2 * F("4.01") - 8 == F("0.0601") and 4 + 2 == 6 and F(1 + 2, 1 + 1) == F(3, 2) and _all(((1 / 4.01, "0.249377"), ((0.249377 - 0.25) / 0.01, "-0.0623"), (e1(1e-6), "-0.0625"), (-1 / 16, "-0.0625"))) and abs((9.0001 - 9) / (math.sqrt(9.0001) - 3) - 6) < 1e-4 and g1(F("3.01")) == 601 and g1(F("2.99")) == -599, says="(a) 3. (b) $$\\tfrac83$$. (c) 6. (d) $$\\tfrac32$$. (e) $$-\\tfrac{1}{16}$$. (f) 6. (g) No limit.")
    t = math.tan
    a(2, _all(((math.sin(0.5) / 0.1, "4.794"), (t(0.2), "0.20271"), (math.sin(0.3), "0.29552"), (0.20271 / 0.29552, "0.6859"), (math.cos(0.3), "0.955336"), ((1 - 0.955336) / 0.01, "4.4664"), (t(0.1), "0.1003347"), (math.sin(0.1), "0.0998334"), ((0.1003347 - 0.0998334) / 0.001, "0.5013"), (math.sin(0.05) / 0.01, "4.9979"), (t(0.02) / math.sin(0.03), "0.66686"), ((1 - math.cos(0.03)) / 0.0001, "4.49966"), ((t(0.01) - math.sin(0.01)) / 1e-6, "0.50001"), (math.sin(math.radians(1e-3)) / 1e-3, "0.01745"))), says="(a) 5. (b) $$\\tfrac23$$. (c) $$\\tfrac92$$. (d) $$\\tfrac{\\pi}{180}$$. (e) $$\\tfrac12$$.")
    a(3, all(abs(x * math.sin(math.pi / x)) <= abs(x) for x in (0.3, -0.07, 0.0013)) and 3**2 - 3 - 6 == 0 == 3**2 - 9 and all(0 < x * x for x in (0.1, -0.1)), says="(a) true, (b) false, (c) false, (d) false, (e) true, (f) true.")
    third = lambda x: 4 + (x - 2) ** 2 * math.sin(math.pi / (x - 3))
    a(4, all(4 - (x - 2) ** 2 <= third(x) <= 4 + (x - 2) ** 2 for x in (2.5, 2.9, 2.99, 3.01, 3.3, 0.0)) and 4 - (3 - 2) ** 2 == 3 and 4 + (3 - 2) ** 2 == 5 and third(3 + 2 / 5) - third(3 + 2 / 3) > 3, says="(a) 4. (b) 4. (c) Cannot be decided. (d) 0.")
    h = lambda x: 12 * x - 5 * x * x
    a(5, h(F("0.4")) == 4 and h(F("0.41")) == F("4.0795") and (h(F("0.41")) - 4) / F("0.01") == F("7.95") == 10 - 5 * F("0.41") and h(F("1.2")) == F("7.2") and (h(F("1.3")) - h(F("1.2"))) / F("0.1") == F("-0.5") and h(F("1.3")) - h(F("1.2")) == F("-0.05") and (h(F("1.21")) - h(F("1.2"))) / F("0.01") == F("-0.05") and h(F("2.4")) == 0 and (h(F("2.41")) - 0) / F("0.01") == -5 * F("2.41") and 10 - 5 * F("0.4") == 8, says="(a) 8 metres per second, upwards. (b) 0. (c) The limit exists and is 0. (d) 12 metres per second, downwards.")
    g0, R = 9.81, 6371000.0
    pull = lambda x: g0 * R * R / (R + x) ** 2
    slope = lambda x: -g0 * (2 * R + x) / (R + x) ** 2
    a(6, _all(((2 * g0 / R * 1e6, "3.08"), (pull(1.0), "9.809996920"), (slope(1.0) * 1e6, "-3.079579"), (slope(1.0) * 1e6, "-3.0796"), (3.0796e-6 * 8849, "0.02725"), (pull(8849.0), "9.78281"), (g0 - pull(8849.0), "0.02719"), (0.02719 / 9.81 * 100, "0.277"), (0.00277 * 70, "0.19"), (slope(1000.0) * 1e6, "-3.0789"))) and F("9.809996920") - F("9.81") == F("-0.000003080") and F("9.81") - F("0.02725") == F("9.78275") and 2 * 6371000 + 1 == 12742001 and rounds_to((0.02725 / (g0 - pull(8849.0)) - 1) * 100, "0.2") and F(70) - F("0.19") == F("69.81"), says="(a) $$-\\tfrac{2g_0}{R} = -3.08 \\cdot 10^{-6}$$ newtons for each metre. (b) $$-3.080 \\cdot 10^{-6}$$, with four digits left of ten. Use $$-g_0\\,\\tfrac{2R + h}{(R + h)^2}$$. (c) About 9.7828 newtons, and the scale shows 69.81 kg.")
    snell = lambda d: math.degrees(math.asin(math.sin(math.radians(d)) / 1.5))
    a(7, _all(((0.5 / 1.5, "0.333333"), (snell(30), "19.471"), (snell(30) / 30, "0.64904"), (math.sin(math.radians(10)), "0.173648"), (0.173648 / 1.5, "0.115765"), (snell(10), "6.6478"), (snell(10) / 10, "0.66478"), (math.sin(math.radians(1)), "0.0174524"), (0.0174524 / 1.5, "0.0116349"), (snell(1), "0.666648"), (1 / 1.5, "0.66667"), (1 / 1.33, "0.752"), (t(math.radians(snell(1))), "0.0116357"), (t(math.radians(1)), "0.0174551"), (0.0116357 / 0.0174551, "0.66661"))), says="(a) 19.471°, 6.6478° and 0.666648°, with the quotients 0.64904, 0.66478 and 0.666648. (b) $$\\tfrac1n = 0.66667$$. (c) $$\\tfrac1n$$ again, so the depth seen from above is $$\\tfrac{D}{n}$$ as a limit.")
    top = lambda x: math.cos(x) - 1
    a(8, _all(((top(0.1), "-0.0049958"), (top(0.1) / 0.1, "-0.04996"), (top(0.1) / 0.01, "-0.49958"), (top(0.1) / 0.001, "-4.9958"), (top(0.01) * 1e4, "-0.499996"), (top(0.01) / 0.01, "-0.0050000"), (top(0.01) / 1e-4, "-0.4999958"), (top(0.01) / 1e-6, "-49.9996"))), says="(i) Result right, reason wrong: the limit is 0 because the quotient is −x times something with the limit $$\\tfrac12$$. (ii) Wrong: the limit is $$-\\tfrac12$$. (iii) Wrong: there is no limit.")
    amount = lambda ka, ke=0.2, hours=3.0, dose=100.0: dose * ka / (ka - ke) * (math.exp(-ke * hours) - math.exp(-ka * hours))
    a(9, _all(((amount(0.3), "42.67"), (amount(0.21), "34.06"), (amount(0.201), "33.04"), (amount(0.199), "32.81"), (amount(0.19), "31.76"), (math.exp(-0.6), "0.548812"), (math.exp(-0.9), "0.406570"), (300 * 0.142242, "42.67"), (100 * 0.2 * 3 * 0.548812, "32.93"), (math.exp(-0.6), "0.54881164"), (math.exp(-0.6003), "0.54864702"), (100 * 0.2001 / 0.0001 * 0.00016462, "32.9405"), (amount(0.2001), "32.9402"))) and F("0.548812") - F("0.406570") == F("0.142242") and F("0.54881164") - F("0.54864702") == F("0.00016462"), says="(a) Equal rates. The amounts are 42.67, 34.06 and 33.04 mg from above and 31.76 and 32.81 mg from below. (b) $$D\\,k_e\\,t\\,e^{-k_e t} = 32.93$$ mg. (c) Switch to the formula of the limit when the rates are equal or nearly equal.")
    row = lambda p: math.sin(4 * p) / math.sin(p / 2)
    a(10, _all(((math.sin(0.4), "0.389418"), (math.sin(0.05), "0.0499792"), (0.389418 / 0.0499792, "7.7916"), (math.sin(0.04), "0.0399893"), (math.sin(0.005), "0.00499998"), (row(0.01), "7.9979"), (math.pi / 4, "0.7854"), (math.sin(math.pi / 8), "0.3827"), (row(2 * math.pi + 0.1), "-7.7916"))) and abs(row(1e-5) - 8) < 1e-6 and abs(row(2 * math.pi + 1e-5) + 8) < 1e-4 and abs(row(math.pi / 4)) < 1e-12 and F(343) / F("0.5") == 686, says="(a) 8. (b) 7.7916 and 7.9979. (c) $$\\varphi = \\tfrac{\\pi}{4}$$, by putting the number in. (d) −8, a second beam of full strength, for tones of 686 swings per second and above.")
    a(11, F("2.01") ** 4 == F("16.32240801") and rounds_to(F("0.32240801") / F("0.01"), "32.24") and 4 * 2**3 == 32 and all(x**5 - 3**5 == (x - 3) * sum(x ** (4 - j) * 3**j for j in range(5)) for x in (F(7, 2), F(-2), F(10))) and all((1 / x - F(1, 4)) / (x - 4) == -1 / (4 * x) for x in (F(9, 2), F(3))) and _all(((math.sqrt(4.01), "2.0024984"), ((2.0024984 - 2) / 0.01, "0.24984"))), says="(a) 32. (b) Shown. (c) Yes: $$-\\tfrac{1}{a^2}$$ and $$\\tfrac{1}{2\\sqrt{a}}$$, as the pattern says. (d) The rate of change of $$x^n$$ at a.")
    a(12, all(abs(math.sqrt(x) - math.sqrt(p)) <= abs(x - p) / math.sqrt(p) + 1e-15 and abs(math.sin(x) - math.sin(p)) <= abs(x - p) and abs(math.cos(x) - math.cos(p)) <= abs(x - p) for x in (0.0, 0.3, 3.9, 4.1, 50.0) for p in (0.01, 1.0, 4.0, 9.0)) and _all(((math.sqrt(4.1) - 2, "0.0248"), (math.sin(1.1), "0.8912"), (math.sin(1.0), "0.8415"))) and F("0.8912") - F("0.8415") == F("0.0497"), says="Shown. The bounds are $$\\tfrac{\\lvert x - a \\rvert}{\\sqrt{a}}$$ for the root and $$\\lvert x - a \\rvert$$ for the sine and the cosine.")
    a(13, all(math.sin(x) < x < 2 * t(x / 2) < t(x) for x in (0.05, 0.5, 1.0, 1.5)) and _all(((math.sin(1.0), "0.8415"), (t(1.0), "1.5574"), (t(0.5), "0.5463"))) and F("0.5463") * 2 == F("1.0926") and all(n / 2 * math.sin(2 * math.pi / n) < math.pi < n * t(math.pi / n) for n in (6, 96, 10**4)) and abs(10**4 * t(math.pi / 10**4) - math.pi) < 1e-6, says="(a) $$\\pi \\cdot \\tfrac{\\tan w}{w}$$ goes to π, and a constant between two walls with the same limit is that limit. (b) The area of the disc was used to prove the walls. (c) $$\\sin x < x$$ by the shortest way, and $$x < \\tan x$$ by the path through S.")
    # the paper
    a("Goldberg's example", F("3.34") ** 2 == F("11.1556") and 4 * F("1.22") * F("2.28") == F("11.1264") and F("11.1556") - F("11.1264") == F("0.0292") and rounds_to(F("11.1556"), "11.2") and rounds_to(F("11.1264"), "11.1") and F("11.2") - F("11.1") == F("0.1") and F("0.1") / F("0.0292") > 3, says="$$4ac = 4 \\cdot 1.22 \\cdot 2.28 = 11.1264$$")
    a("Goldberg's roots", _all((((-5 + math.sqrt(37)) / 2, "0.541381"), (_small_root(0.1, True), "0.592968"), (_small_root(0.01, True), "0.599282"), (_small_root(0.001, True), "0.599928"), ((-5 - math.sqrt(37)) / 2, "-5.541"), ((-5 - math.sqrt(26.2)) / 0.2, "-50.59"), ((-5 - math.sqrt(25.12)) / 0.02, "-500.6"), ((-5 - math.sqrt(25.012)) / 0.002, "-5000.6"))), says="| r₁ | 0.541381 | 0.592968 | 0.599282 | 0.599928 |")
    a("formula (4) in the machine", _all(((_small_root(1e-12, False), "0.59996"), (_small_root(1e-15, False), "0.444"))) and _small_root(1e-16, False) == 0 and all(abs(_small_root(x, True) - 0.6) < 1e-9 for x in (1e-12, 1e-15, 1e-16)), says="formula (4) gives r₁ = 0.59996 for a = 10⁻¹², then 0.444 for a = 10⁻¹⁵, and 0 for a = 10⁻¹⁶")
    a("the three-digit roots", _all((((-3.34 + math.sqrt(0.0292)) / 2.44, "-1.299"), ((-3.34 - math.sqrt(0.0292)) / 2.44, "-1.439"), (math.sqrt(0.1), "0.316"), ((-3.34 + 0.316) / 2.44, "-1.239"), ((-3.34 - 0.316) / 2.44, "-1.498"))), says="finds −1.239 and −1.498")
    a("ulps", F("0.1") - F("0.0292") == F("0.0708") and F("0.0708") / F("0.001") == F("70.8") and F("0.0708") / F("0.0001") == 708 and rounds_to(F("0.0708") / F("0.0292") * 100, "242"), says="is 242%")
    a("the logarithm trick", abs(1e-10 * math.log(1 + 1e-10) / ((1 + 1e-10) - 1) - (1e-10 - 0.5e-20)) < 1e-24 and abs(math.log(1 + 1e-10) / 1e-10 - 1) > 1e-8 and 1 + 1e-17 == 1 and rounds_to(math.log(1 + 1e-15) / 1e-15 * 100 - 100, "11"), says="At 10⁻¹⁵ it is 11% too large")


# ----- 8.4 limits at infinity and infinite limits -----


def _soft(scores, tau):
    """Softmax with a temperature, after the largest score is subtracted."""
    top = max(scores)
    powers = [math.exp((s - top) / tau) for s in scores]
    return [p / sum(powers) for p in powers]


def _horn10(t):
    """The horn of lesson 8.2 at a microphone 10 m beside the track."""
    s = 25 * t
    return 700 * 343 / (343 + 25 * s / math.hypot(10, s))


@page(S + "limits-at-infinity-and-infinite-limits/")
def _(a):
    R = 6371
    W = lambda h: 62.5 * h / (R + h)
    top = lambda v: R * v * v / (125 - v * v)
    a("the constants", rounds_to(9.81 * 6371 / 1000, "62.5") and F(1, 2) * 1000**2 == 500000 and rounds_to(math.sqrt(125), "11.18") and all(close(v * v / 2, W(top(v))) for v in (2, 8, 11.1)), says="At $$v = \\sqrt{125} = 11.18$$ km/s")
    a("opening table", _all(((top(2), "211"), (top(5), "1593"), (top(8), "6684"), (top(10), "25484"), (top(11), "192723"), (top(11.1), "438531"), (top(11.15), "1169090"), (top(11.17), "3439648"), (top(11.2), "-1816314"))), says="| 10 km/s | 25,484 km | 11.17 km/s | 3,439,648 km |")
    a("opening, the jumps", 166500 < top(11) - top(10) < 167500 and 245500 < top(11.1) - top(11) < 246500 and top(11.1) - top(11) > top(11) and top(11.1) > 384400 > top(11), says="The next tenth of a kilometre per second adds 246,000 km")
    a("step 1 table", _all(((W(400), "3.69"), (62.5 - W(400), "58.81"), (W(35786), "53.05"), (62.5 - W(35786), "9.45"), (W(384400), "61.48"), (62.5 - W(384400), "1.02"), (W(1.5e6), "62.24"), (62.5 - W(1.5e6), "0.26"), (W(1e8), "62.496"), (62.5 - W(1e8), "0.004"))), says="| 384,400 km, the Moon's distance | 61.48 | 1.02 |")
    big = 1e9
    a("step 1, three cases", abs((2 * big**2 + 3 * big) / (5 * big**2 - 1) - 0.4) < 1e-8 and abs((3 * big + 1) / (big**2 + 4)) < 1e-8 and (big**2 + 1) / (big + 2) > 1e8 and abs(100 / (40 + 60 / big) - 2.5) < 1e-8, says="goes to 2.5.")
    a("step 1, how far", 99 * 6371 == 630729 and 6371 + 630729 == 637100 and all(close(W(h), 62.5 - 62.5 * 6371 / (6371 + h)) for h in (400, 35786, 1e7)) and close(6371 / (6371 + 999 * 6371), 0.001), says="so when $$h > 630{,}729$$ km")
    a("step 2", 6371 * 125 == 796375 and top(11.18) > 1e8 and top(11.19) < 0 and (3 + 1) == 4 and all(close((x - 2) / (x - 2) ** 2, 1 / (x - 2)) for x in (1.9, 2.3)), says="$$6371 \\cdot 125 = 796{,}375$$")
    a("step 3", len(str(int(math.exp(100)))) == 44 and all(-1 / x <= math.sin(x) / x <= 1 / x for x in (0.5, 7.0, 300.0)) and math.exp(-1 / 0.01) < 1e-40 and abs((3 * math.exp(40) + 2) / (math.exp(40) + 5) - 3) < 1e-9 and abs((3 * math.exp(-40) + 2) / (math.exp(-40) + 5) - 0.4) < 1e-9 and abs(math.atan(1e9) - math.pi / 2) < 1e-8, says="a number with 44 digits")
    two = lambda x: x / math.sqrt(x * x + 1)
    a("step 4", rounds_to(two(-1000), "-0.9999995") and abs(two(1e8) - 1) < 1e-9 and abs(two(-1e8) + 1) < 1e-9, says="$$f(-1000) = -0.9999995$$")
    drift = lambda x: math.sqrt(x * x + x) - x
    a("step 5, the machine", rounds_to(drift(1e4), "0.4999875") and drift(1e8) == 0.5 and drift(1e12) == 0.5 and drift(1e16) == 2.0 and drift(1e17) == 0.0 and all(close(drift(x), 1 / (math.sqrt(1 + 1 / x) + 1), rel=1e-6) for x in (3.0, 50.0, 1e4)), says="| the computer says | 0.4999875 | 0.5 | 0.5 | 2.0 | 0.0 |")
    six = lambda x: math.sqrt(x * x + 6 * x)
    a("step 6", all((x - 1) * (2 * x + 5) + 4 == 2 * x * x + 3 * x - 1 and (x - 1) * (2 * x + 5) == 2 * x * x + 3 * x - 5 for x in (F(7, 2), F(-3), F(11))) and rounds_to(six(1000), "1002.996") and all(close(six(x) - (x + 3), -9 / (six(x) + x + 3), rel=1e-6) and close(six(x) - x, 6 / (math.sqrt(1 + 6 / x) + 1), rel=1e-6) for x in (2.0, 40.0, 900.0)) and abs(six(-1e6) - (1e6 - 3)) < 1e-4 and all(close((x + 3) ** 2 - six(x) ** 2, 9) for x in (1.0, -7.5)), says="$$f(1000) = \\sqrt{1{,}006{,}000} = 1002.996$$")
    a("the derivation", all(close(W(1 / u), 62.5 / (6371 * u + 1)) for u in (0.5, 1e-3, 1e-7)) and 1 / math.sqrt(1 / 0.01**2 + 1) < 0.01, says="$$W = \\frac{62.5 \\cdot \\dfrac{1}{u}}{6371 + \\dfrac{1}{u}} = \\frac{62.5}{6371\\,u + 1}$$")
    # examples
    A = lambda n, old=40: (F(16, 5) * old + 5 * n) / (old + n)
    a("ratings", 40 * F("3.2") == 128 and all(A(n) == 5 - F(72, 40 + n) for n in (0, 7, 91, 1400)) and _all(((72 / 0.55, "130.9"), (583 / 131, "4.4504"), (578 / 130, "4.4462"), (720 / 0.55 - 400, "909.1"))) and F(72) / F("0.05") == 1440 and A(91) == F(583, 131) and A(90) == F(578, 130) and A(1400) == F("4.95") == F(7128, 1440) and min(n for n in range(3000) if A(n) >= F("4.45")) == 91 and min(n for n in range(3000) if A(n) >= F("4.95")) == 1400 and 1400 - 91 == 1309 and 400 * F("1.8") == 720 and min(n for n in range(20000) if A(n, 400) >= F("4.45")) == 910 and min(n for n in range(20000) if A(n, 400) >= F("4.95")) == 14000, says="**Answer:** The average tends to 5. The app shows 4.5 after 91 new ratings and 5.0 after 1,400.")
    C = lambda th: (th + 273.15) / th
    a("heat pump", _all(((C(35), "8.80"), (C(55), "5.97"), (C(30), "10.1"), (C(70), "4.9"), (273.15 / 35, "7.80"), (C(35) / 2, "4.40"), (C(55) / 2, "2.98"), (10000 / 4.40, "2273"), (10000 / 2.98, "3356"), (1083 / 3356 * 100, "32"))) and F("273.15") / F("0.1") == F("2731.5") and 3356 - 2273 == 1083 and C(1e-9) > 1e11 and C(-1e-9) < -1e11, says="**Answer:** (a) 8.80 and 5.97.")
    a("the horn far away", _all(((700 * 343 / 318, "755.0"), (700 * 343 / 368, "652.4"), (_horn10(-100), "755.03"), (_horn10(-10), "754.98"), (_horn10(-3), "754.51"), (_horn10(-1), "750.81"), (_horn10(1), "655.63"), (_horn10(3), "652.83"), (_horn10(10), "652.48"), (_horn10(100), "652.45"), (_horn10(1) - 700 * 343 / 368, "3.2"), (_horn10(3) - 700 * 343 / 368, "0.4"))) and _horn10(0) == 700 and 25 * -100 / math.hypot(10, 2500) < 0, says="| Hz | 755.03 | 754.98 | 754.51 | 750.81 | 700 | 655.63 | 652.83 | 652.48 | 652.45 |")
    # problems
    p1 = (lambda x: (4 * x * x - 3 * x) / (2 * x * x + 7), lambda x: (5 * x + 1) / (x * x - 4), lambda x: (2 * x - 1) / math.sqrt(x * x + 3), lambda x: (5 * math.exp(x) + 2) / (math.exp(x) + 4), lambda x: math.sqrt(x * x + 4 * x) - x, lambda x: math.cos(x) / math.sqrt(x))
    a(1, _all(((p1[0](100), "1.984"), (p1[2](100), "1.990"), (p1[4](100), "1.980"), (p1[2](-100), "-2.010"), (p1[3](-20), "0.5000"))) and abs(p1[0](1e7) - 2) < 1e-6 and abs(p1[1](-1e7)) < 1e-6 and abs(p1[2](1e7) - 2) < 1e-6 and abs(p1[2](-1e7) + 2) < 1e-6 and abs(p1[3](40) - 5) < 1e-9 and abs(p1[4](1e6) - 2) < 1e-5 and abs(p1[5](1e8)) < 1e-3, says="**Answer:** (a) 2. (b) 0. (c) 2. (d) −2. (e) 5. (f) $$\\tfrac12$$. (g) 2. (h) 0.")
    q = (lambda x: (x + 1) / (x - 3), lambda x: 5 / (x + 2) ** 2, lambda x: (x * x - 4) / (x - 2) ** 2, lambda x: (x * x - 4) / (x - 2), lambda x: math.exp(1 / x), lambda x: 1 / x - 1 / (x * x), math.tan)
    e = 1e-7
    a(2, F("3.99") / F("-0.01") == -399 and F("4.01") / F("0.01") == 401 and _all(((math.exp(10), "22026"), (math.exp(-10), "0.000045"))) and 100 - 10000 == -9900 and -100 - 10000 == -10100 and q[0](3 - e) < -1e6 and q[0](3 + e) > 1e6 and q[1](-2 - e) > 1e6 and q[1](-2 + e) > 1e6 and q[2](2 - e) < -1e6 and q[2](2 + e) > 1e6 and abs(q[3](2 - e) - 4) < 1e-5 and abs(q[3](2 + e) - 4) < 1e-5 and q[4](-0.001) < 1e-300 and q[4](0.002) > 1e200 and q[5](e) < -1e6 and q[5](-e) < -1e6 and q[6](math.pi / 2 - e) > 1e6 and q[6](math.pi / 2 + e) < -1e6, says="**Answer:** (a) −∞ and ∞. (b) ∞ and ∞. (c) −∞ and ∞. (d) 4 and 4, a hole. (e) 0 and ∞. (f) −∞ and −∞. (g) ∞ and −∞.")
    x = 1000
    a(3, rounds_to(3 / x**2, "0.000003") and F(1, x) / x**2 == F(1, 10**9) and x**2 * x == 10**9 and rounds_to((x**2 + 3) / x**2, "1.000003") and (x + 5) - x == 5 and 2 * x - x == x, says="**Answer:** (a) ∞. (b) Cannot be decided. (c) Cannot be decided. (d) 0. (e) Cannot be decided. (f) −∞. (g) 0. (h) ∞. (i) 0. (j) 1.")
    a(4, abs(math.sin(5 * math.pi) / (5 * math.pi)) < 1e-15 and all(5 + 1 / x > 5 for x in (10.0, 1e6)) and (1.0**2 - 1) == 0 and abs(math.atan(1e9) - math.pi / 2) < 1e-8 and math.exp(-50) < 1e-20, says="**Answer:** True: (a), (c), (f), (h). False: (b), (d), (e), (g), (i), (j).")
    U = lambda al: F(1, 2) * (1 + 1 / (1 - F(al)) ** 2)
    a(5, [U(s) for s in ("0.5", "0.75", "0.9", "0.99")] == [F("2.5"), F("8.5"), F("50.5"), F("5000.5")] and U("0.999") == F("500000.5") and U("0") == 1 and _all(((1 / math.sqrt(19), "0.2294"), (1 - 1 / math.sqrt(19), "0.7706"), (0.2294**2, "0.05262"), (1 / 0.05262, "19.0"), (1 / math.sqrt(1999), "0.0224"))) and F(1 + 1000, 2) == F("500.5") and sum(range(1, 1001)) / 1000 == 500.5 and 22 < 1000 / math.sqrt(1999) < 23, says="**Answer:** (a) 2.5, 8.5, 50.5 and 5,000.5 slots. (b) 1 and ∞. (c) Up to about 77%.")
    cap = lambda b, s=1000.0: b * math.log2(1 + s / b)
    a(6, _all(((math.log2(11), "3.4594"), (math.log2(1.1), "0.137504"), (math.log2(1.01), "0.014355"), (math.log2(1.001), "0.001442"), (cap(100), "345.9"), (cap(1e4), "1375.0"), (cap(1e5), "1435.5"), (cap(1e6), "1442.0"), (1 / math.log(2), "1.4427"), (1000 / math.log(2), "1442.7"), (1000 / 1442.7 * 100, "69"), (cap(1e4) / 1442.7 * 100, "95"))) and cap(1000) == 1000 and (1442.7 - 1442.0) / 1442.7 < 0.0005 and abs(cap(1e12) - 1000 / math.log(2)) < 1e-3, says="**Answer:** (a) 345.9, 1,000, 1,375.0, 1,435.5 and 1,442.0 bits per second.")
    eight = lambda x: math.sqrt(x * x + 8 * x) - x
    a(7, _all(((eight(100), "3.923"), (eight(1e4), "3.9992"), (math.sqrt(10800), "103.923"))) and eight(1e17) == 0.0 and all(close(eight(x), 8 / (math.sqrt(1 + 8 / x) + 1), rel=1e-6) for x in (5.0, 300.0)) and all((x + 4) ** 2 - 16 == x * x + 8 * x for x in (F(3), F(-9, 2))), says="**Answer:** The limit is 4.")
    s = lambda x: x / (1 + abs(x))
    a(8, _all(((s(5), "0.8333"), (s(10), "0.9091"), (0.9091 - 0.8333, "0.0758"), (math.tanh(5), "0.99990920"), (math.tanh(10), "0.99999999588"), (math.tanh(10) - math.tanh(5), "0.0000908"), (0.5 * math.log(199), "2.647"))) and s(99) == 0.99 and close(math.tanh(0.5 * math.log(199)), 0.99) and all(close(1 - s(x), 1 / (1 + x)) and close(1 - math.tanh(x), 2 / (math.exp(2 * x) + 1), rel=1e-6) for x in (0.3, 2.0, 7.0)) and abs(s(-1e9) + 1) < 1e-8 and abs(math.tanh(-30) + 1) < 1e-12, says="**Answer:** (a) Both go to 1 on the right and to −1 on the left.")
    vdw = lambda v: 24.94 / (v - 0.0427) - 3.64 / (v * v)
    a(9, _all(((24.94 / 25, "0.998"), (24.94 / 0.1, "249.4"), (vdw(25), "0.993"), (vdw(1), "22.41"), (vdw(0.1), "71.3"), (24.94 / 0.9573, "26.05"), (24.94 / 0.0573, "435.3"), (3.64 / 0.0427**2, "1996"), (vdw(25) * 25, "24.84"), ((24.94 - 24.84) / 24.94 * 100, "0.4"), ((24.94 - 22.41) / 24.94 * 100, "10"), (24.94 / -0.0027, "-9237"), (vdw(0.04), "-11512"), (24.94 / 24.9573, "0.9993"), (3.64 / 625, "0.0058"), (vdw(25), "0.9935"), (0.9935 * 25, "24.84"))) and F("26.05") - F("3.64") == F("22.41") and F("435.3") - 364 == F("71.3") and F("3.64") / F("0.0016") == 2275 and -9237 - 2275 == -11512 and vdw(0.0427 + 1e-9) > 1e9 and abs(vdw(1e9) * 1e9 - 24.94) < 1e-6, says="**Answer:** (a) 0.998, 24.94 and 249.4 bar against 0.993, 22.41 and 71.3 bar.")
    g = lambda x: (x + 4 / x) / 2
    seq = [1000.0]
    for _ in range(12):
        seq.append(g(seq[-1]))
    a(10, _all(tuple(zip(seq[1:], ("500.002", "250.005", "125.0105", "62.5212", "31.2926", "15.7102", "7.9824", "4.2418", "2.5924", "2.0677", "2.0011", "2.0000")))) and rounds_to(g(0.001), "2000.0005") and rounds_to(math.log2(500), "9") and g(2) == 2 and F("500.002") - 500 == F(2, 1000) and all(close(g(x) - x / 2, 2 / x) for x in (-50.0, 0.1, 1e4)) and all(seq[i + 1] / seq[i] < 0.54 for i in range(8)) and seq[9] / seq[8] > 0.6, says="**Answer:** (a) The vertical asymptote x = 0 and the slant asymptote y = x/2.")
    a(11, 1 / math.sqrt(10000) == 0.01 and 101**2 - 100 * 101 == 101 and _all(((math.pi / 2, "1.571"), (math.pi / 2 + 2, "3.571"), (3 * math.pi / 2, "4.712"), (3 * math.pi / 2 - 2, "2.712"))) and all(x + math.sin(x) >= x - 1 for x in (1.0, 50.0, 1e4)) and abs(700 * math.pi * math.sin(700 * math.pi)) < 1e-6, says="**Answer:** (a) The distance $$\\tfrac{1}{t^2}$$ works.")
    pts = lambda k: (math.sqrt(math.pi / 2 + 2 * math.pi * k), math.sqrt(3 * math.pi / 2 + 2 * math.pi * k))
    chord = lambda k: (-1 / pts(k)[1] - 1 / pts(k)[0]) / (pts(k)[1] - pts(k)[0])
    a(12, _all(((pts(1)[0], "2.80250"), (pts(1)[1], "3.31596"), (1 / pts(1)[0], "0.35682"), (-1 / pts(1)[1], "-0.30157"), (chord(1), "-1.282"), (pts(10)[0], "8.02513"), (pts(10)[1], "8.21853"), (1 / pts(10)[0], "0.12461"), (-1 / pts(10)[1], "-0.12168"), (chord(10), "-1.273"), (pts(100)[0], "25.09760"), (pts(100)[1], "25.16011"), (1 / pts(100)[0], "0.03984"), (-1 / pts(100)[1], "-0.03975"), (chord(100), "-1.273"), (-0.65839 / 0.51346, "-1.282"), (-0.24629 / 0.19340, "-1.273"), (4 / math.pi, "1.2732"), (math.log(2), "0.693"), (math.log(1.1), "0.0953"), (math.log(1.01), "0.00995"), (math.log(1.001), "0.0009995"))) and F("-0.30157") - F("0.35682") == F("-0.65839") and F("3.31596") - F("2.80250") == F("0.51346") and F("-0.12168") - F("0.12461") == F("-0.24629") and F("8.21853") - F("8.02513") == F("0.19340") and abs(chord(10**6) + 4 / math.pi) < 1e-6, says="**Answer:** (a) 0, by the squeeze. (b) −1.282, −1.273, −1.273, tending to $$-\\tfrac{4}{\\pi}$$.")
    f13 = lambda x: (2 * x**3 + x * x + 5) / (x * x + 1)
    r13 = lambda x: math.sqrt(4 * x * x + 12 * x)
    a(13, all((2 * x + 1) * (x * x + 1) + (-2 * x + 4) == 2 * x**3 + x * x + 5 and f13(x) - 2 * x == (x * x - 2 * x + 5) / (x * x + 1) for x in (F(5, 2), F(-4), F(30))) and _all(((r13(100), "202.978"), (math.sqrt(41200), "202.978"), (r13(-100), "196.977"), (math.sqrt(38800), "196.977"), (f13(100), "200.980"))) and abs(r13(1e7) - (2e7 + 3)) < 1e-5 and abs(r13(-1e7) - (2e7 - 3)) < 1e-5 and all(close(r13(x) + 2 * x, 12 * x / (r13(x) - 2 * x), rel=1e-6) for x in (-5.0, -400.0)), says="**Answer:** (a) Shown. (b) y = 2x + 1. (c) y = 2x + 3 on the right and y = −2x − 3 on the left.")
    # the paper
    y = lambda tau, scores=(2.0, 1.0, 0.5): _soft(scores, tau)
    a("softmax table", _all(((math.exp(2), "7.389"), (math.exp(1), "2.718"), (math.exp(0.5), "1.649"), (math.exp(2) + math.exp(1) + math.exp(0.5), "11.756"), (y(100)[0], "0.3361"), (y(100)[1], "0.3328"), (y(100)[2], "0.3311"), (y(10)[0], "0.3616"), (y(10)[1], "0.3272"), (y(10)[2], "0.3112"), (y(1)[0], "0.6285"), (y(1)[1], "0.2312"), (y(1)[2], "0.1402"), (y(0.5)[0], "0.8438"), (y(0.5)[1], "0.1142"), (y(0.5)[2], "0.0420"), (y(0.2)[0], "0.9928"), (y(0.2)[1], "0.0067"), (y(0.2)[2], "0.0005"), (y(0.1)[0], "0.99995"), (y(0.1)[1], "0.00005"), (y(0.1)[2], "0.00000"))), says="| y₁ | 0.3361 | 0.3616 | 0.6285 | 0.8438 | 0.9928 | 0.99995 |")
    a("softmax limits", all(abs(v - 1 / 3) < 1e-6 for v in y(1e7)) and abs(y(1e-3)[0] - 1) < 1e-12 and y(1e-3)[1] < 1e-12 and all(close(y(t)[0], 1 / (1 + math.exp(-1 / t) + math.exp(-1.5 / t))) for t in (2.0, 0.3)) and all(abs(v - w) < 1e-9 for v, w in zip(_soft((2.0, 2.0, 0.5), 0.01), (0.5, 0.5, 0.0))), says="they go to $$\\tfrac12$$")
    lead = lambda d, tau: 1 / (1 + math.exp(-d / tau))
    rate = lambda d, tau, h=0.0001: (lead(d + h, tau) - lead(d - h, tau)) / (2 * h)
    a("softmax rates", _all(((rate(0, 1), "0.25"), (rate(0, 0.5), "0.50"), (rate(0, 0.1), "2.50"), (rate(0, 0.01), "25.0"), (rate(1, 1), "0.1966"), (rate(1, 0.5), "0.2100"), (rate(1, 0.1), "0.00045"), (rate(1, 0.01), "0.00000"))) and all(close(lead(d, t), _soft((d, 0.0), t)[0]) for d in (0.0, 1.0, -2.0) for t in (1.0, 0.1)), says="| rate at a lead of 1 | 0.1966 | 0.2100 | 0.00045 | 0.00000 |")
    a("the schedule", 69250 < math.log(2) / 1e-5 < 69350 and 6880 < math.log(2) / 1e-4 < 6960 and max(0.5, math.exp(-1e-5 * 70000)) == 0.5 and max(0.5, math.exp(-1e-5 * 69000)) > 0.5, says="after about 69,300 steps")
    a("work it", _all(((lead(2, 1), "0.8808"), (lead(2, 0.5), "0.9820"), (math.log(99), "4.595"), (2 / math.log(99), "0.435"), (lead(1, 0.5), "0.8808"), (math.log(99), "4.6"))), says="so $$\\tfrac{2}{\\tau} \\geq \\ln 99 = 4.595$$ and $$\\tau \\leq 0.435$$")
    a("too large for the machine", 1.79e308 < math.exp(709.78) < float("inf") == 1.8e308, says="about $$1.8 \\cdot 10^{308}$$")


# ----- 8.5 limits of sequences -----


def _lake(r, x0, n):
    """The shares of a lake with the rate r for the summers 0 to n."""
    xs = [x0]
    for _ in range(n):
        xs.append(r * xs[-1] * (1 - xs[-1]))
    return xs


def _means(a, b, n):
    """n steps of the arithmetic-geometric mean, as a list of pairs."""
    out = [(a, b)]
    for _ in range(n):
        a, b = (a + b) / 2, math.sqrt(a * b)
        out.append((a, b))
    return out


def _kelly(stake, q=0.6):
    """Kelly's growth rate in bits per bet."""
    return q * math.log2(1 + stake) + (1 - q) * math.log2(1 - stake)


def _key_presses(count):
    """A calculator with nine decimals: what it shows after each press of the root key, starting from 2."""
    from decimal import Decimal, localcontext

    shown = []
    with localcontext() as ctx:
        ctx.prec = 40
        x = Decimal(2)
        for _ in range(count):
            x = x.sqrt().quantize(Decimal("0.000000001"))
            shown.append(x)
    return shown


def _kepler(m, e, n):
    """E_0 = M and n steps of E -> M + e sin E."""
    out = [m]
    for _ in range(n):
        out.append(m + e * math.sin(out[-1]))
    return out


@page(S + "limits-of-sequences/")
def _(a):
    up, low = _lake(2.8, 0.2, 60), _lake(3.2, 0.2, 60)
    L = 9 / 14
    a("opening table", _all(((up[1], "0.4480"), (up[2], "0.6924"), (up[3], "0.5963"), (up[4], "0.6740"), (up[5], "0.6152"), (up[6], "0.6628"), (up[7], "0.6258"), (up[8], "0.6557"), (up[9], "0.6321"), (up[20], "0.6438"), (up[30], "0.6430"), (low[1], "0.5120"), (low[2], "0.7995"), (low[3], "0.5129"), (low[4], "0.7995"), (low[5], "0.5130"), (low[6], "0.7995"), (low[7], "0.5130"), (low[8], "0.7995"), (low[9], "0.5130"), (low[20], "0.7995"), (low[30], "0.7995"), (1 - 1 / 2.8, "0.643"))) and 1 - 1 / 3.2 == 0.6875 and close(3.2 * 0.6875 * 0.3125, 0.6875), says="| 5 | 0.6152 | 0.5130 | 30 | 0.6430 | 0.7995 |")
    a("step 1", all(F(1, n + 1) < t and F(1, n) >= t for n, t in ((10, F(1, 10)), (100, F(1, 100)), (1000, F(1, 1000)), (10**6, F(1, 10**6)))) and abs(up[9] - L) > 0.01 and all(abs(v - L) < 0.01 for v in up[10:]) and abs(up[19] - L) >= 0.001 and all(abs(v - L) < 0.001 for v in up[20:]), says="within 0.01 of 0.6429 from summer 10 on, and within 0.001 from summer 20 on")
    f3 = lambda n: (3**n + 2**n) / (3 ** (n + 1) - 2**n)
    a("step 3", _all(((f3(1), "0.714"), (f3(2), "0.565"), (f3(5), "0.395"), (f3(10), "0.341"), (f3(20), "0.3335"))) and abs(1000 * math.sin(1 / 1000) - 1) < 1e-6 and all(abs(math.sin(math.pi * n)) < 1e-12 for n in range(8)), says="The terms are 0.714, 0.565 and 0.395 for n = 1, 2 and 5, then 0.341 for n = 10 and 0.3335 for n = 20.")
    sq = [0.0]
    for k in range(1, 1001):
        sq.append(sq[-1] + 1 / k**2)
    a("step 4", _all(((sq[10], "1.5498"), (sq[100], "1.6350"), (sq[1000], "1.6439"), (math.pi**2 / 6, "1.6449"))) and all(sq[n] < 2 - 1 / n for n in range(2, 1001)), says="$$s_{10} = 1.5498$$, $$s_{100} = 1.6350$$ and $$s_{1000} = 1.6439$$")
    lo = lambda n: (1 + 1 / n) ** n
    hi = lambda n: (1 + 1 / n) ** (n + 1)
    a("step 5", _all(((lo(3), "2.3704"), (lo(4), "2.4414"), (lo(1000), "2.7169"), (hi(3), "3.1605"), (hi(4), "3.0518"), (hi(1000), "2.7196"), (lo(1000), "2.71692"), (hi(1000), "2.71964"), ((1 - 1 / 1000) ** 1000, "0.36770"), ((1 + 2 / 1000) ** 1000, "7.37431"), ((1 + 1e-6) ** 1000, "1.00100"), (math.e**2, "7.38906"), (1 / math.e, "0.36788"), (math.e, "2.71828"), (10**6 * math.log10(1.001), "434"))) and lo(2) == 2.25 and hi(2) == 3.375 and all(lo(n) < lo(n + 1) < math.e < hi(n + 1) < hi(n) for n in range(1, 200)), says="this cage reads $$2.71692 \\le e \\le 2.71964$$")
    nest = [math.sqrt(2)]
    gold = [1.0]
    for _ in range(8):
        nest.append(math.sqrt(2 + nest[-1]))
        gold.append(1 + 1 / gold[-1])
    phi = (1 + math.sqrt(5)) / 2
    a("step 6", _all(((nest[0], "1.41421"), (nest[1], "1.84776"), (nest[2], "1.96157"), (nest[3], "1.99037"), (nest[4], "1.99759"), (gold[3], "1.6667"), (gold[5], "1.625"), (gold[6], "1.6154"), (phi, "1.6180"), (1 / phi, "0.618"))) and gold[:5] == [1.0, 2.0, 1.5, 1 + 1 / 1.5, 1.6] and 0.618**15 <= 0.001 < 0.618**14 and all(abs(gold[n + 1] - phi) <= 0.618034 * abs(gold[n] - phi) for n in range(8)), says="at most 0.001 after 14 steps")
    c = lambda m: (1 - 1 / m) ** m
    a("the derivation", _all(((100**0.01, "1.0471"), (1 + math.sqrt(2 / 99), "1.1421"), (1 / 11, "0.0909"), (math.log(1.1), "0.0953"))) and all(close(hi(n), 1 / c(n + 1)) and 1 / (n + 1) < math.log(1 + 1 / n) < 1 / n for n in (1, 2, 7, 50, 3000)) and all(c(m) < c(m + 1) for m in range(1, 200)) and all(n / (n + 2) < math.log(1 + u) / u < (n + 1) / n for n, u in ((1, 0.7), (3, 0.3), (99, 0.0101))), says="For n = 10 this reads $$0.0909 < 0.0953 < 0.1$$.")
    # examples
    root = lambda k: 2 ** (1 / 2**k)
    ak = lambda k: 2**k * (root(k) - 1)
    keys = _key_presses(33)
    calc = lambda k: 2**k * (float(keys[k - 1]) - 1)
    a("example 1", _all(((root(1), "1.414213562"), (root(2), "1.189207115"), (root(3), "1.090507733"), (root(5), "1.021897149"), (root(10), "1.000677131"), (ak(1), "0.828427"), (ak(2), "0.756828"), (ak(3), "0.724062"), (ak(5), "0.700709"), (ak(10), "0.693382"), (math.log(2), "0.693147"), (0.828427 - 0.693147, "0.135280"), (0.756828 - 0.693147, "0.063681"), (0.724062 - 0.693147, "0.030915"), (0.700709 - 0.693147, "0.007562"), (0.693382 - 0.693147, "0.000235"), (0.007562 / 0.000235, "32.2"), (1024 * (10 ** (1 / 1024) - 1), "2.305176"), (math.log(10), "2.302585"), (10 ** (1 / 1024), "1.002251148"), (0.000677131 / 0.002251148, "0.30079"), (math.log10(2), "0.30103"), (2**20 * 0.000000661, "0.693109"), (2**15 * 0.000021153, "0.693142"), (2**25 * 0.000000020, "0.671"))) and 1.4e-16 < (2.305176 - 2.302585) / 2**44 < 1.55e-16 and [str(keys[k - 1]) for k in (15, 20, 25, 30)] == ["1.000021153", "1.000000661", "1.000000020", "1.000000000"] and min(range(1, 34), key=lambda k: abs(calc(k) - math.log(2))) == 15 and all(calc(k) == 0 for k in range(30, 34)), says="$$2^{20} \\cdot 0.000000661 = 0.693109$$")
    am = _means(1.0, math.cos(math.radians(30)), 3)
    t0 = 2 * math.pi * math.sqrt(2.5 / 9.81)
    a("example 2", _all(((am[0][1], "0.8660254"), (am[1][0], "0.9330127"), (am[1][1], "0.9306049"), (am[2][0], "0.9318088"), (am[2][1], "0.9318080"), (am[3][0], "0.9318084"), (am[3][1], "0.9318084"), (am[0][0] - am[0][1], "0.1339746"), (am[1][0] - am[1][1], "0.0024078"), (am[2][0] - am[2][1], "0.0000008"), (t0, "3.172"), (3.172 / 0.9318084, "3.404"), (math.pi / 3, "1.0472"), (1 + 1.0472**2 / 16, "1.0685"), (3.172 * 1.0685, "3.389"), (100 / 0.9318084 - 100, "7.3"), (1 / _means(1.0, math.cos(math.pi / 4), 8)[-1][0], "1.180"), (1 + (math.pi / 2) ** 2 / 16, "1.154"))) and all(close(p[0] - p[1], (math.sqrt(q[0]) - math.sqrt(q[1])) ** 2 / 2, abs_=1e-9) and p[0] - p[1] <= (q[0] - q[1]) / 2 and q[1] <= p[1] <= p[0] <= q[0] for q, p in zip(am, am[1:])) and 6.5 < (am[0][0] - am[0][1]) ** 2 / (am[1][0] - am[1][1]) < 8 and 0.004 < (1.0732 - 1.0685) / 1.0732 < 0.005, says="$$M(1,\\, 0.8660254) = 0.9318084$$")
    fr = [F(1, 5)]
    for _ in range(5):
        fr.append(F(16, 5) * fr[-1] * (1 - fr[-1]))
    a("example 3", all(close(r * x * (1 - x) - (1 - 1 / r), (1 - r * x) * (x - (1 - 1 / r))) for r in (2.8, 3.2) for x in (0.1, 0.55, 0.9)) and close(2.8 * 0.7 * 0.3, 0.588) and close(2.8 * 0.25, 0.7) and close(1 - 2.8 * 0.5, -0.4) and close(1 - 2.8 * 0.7, -0.96) and all(0.5 <= v <= 0.7 for v in up[2:]) and all(abs(w - L) <= 0.96 * abs(v - L) + 1e-15 for v, w in zip(up[2:], up[3:])) and abs(up[2] - L) <= 0.05 and close(1 - 3.2 * 0.6375, -1.04) and close(1 - 3.2 * 0.7375, -1.36) and fr[1] == F(64, 125) and fr[2] == F(62464, 78125) and all(v.denominator == 5 ** (2 ** (k + 1) - 1) for k, v in enumerate(fr)) and max(low) <= 0.8 and _all(((3.2 * 0.5130 * 0.4870, "0.7995"), ((0.5130 + 0.7995) / 2, "0.656"), (L, "0.6429"))) and all(abs(low[n] - 0.5130) < 1e-4 and abs(low[n + 1] - 0.7995) < 1e-4 for n in (41, 51)), says="$$3.2 \\cdot 0.5130 \\cdot 0.4870 = 0.7995$$")
    # problems
    n = 1000
    a(1, _all((((3 * n * n - n) / (n * n + 5), "2.99899"), (math.sqrt(4 * n * n + 3 * n) - 2 * n, "0.74986"), (n * math.sin(2 / n), "1.9999987"), ((5 * n) ** (1 / n), "1.00855"), ((n * (n + 1) / 2) / n**2, "0.5005"), (math.factorial(10) / 10**10, "0.00036"), (0.99**100, "0.366"), (0.99**1000, "0.00004"))) and abs((3 * 10**12 - 10**6) / (10**12 + 5) - 3) < 1e-5 and abs(math.sqrt(4e12 + 3e6) - 2e6 - 0.75) < 1e-3 and 1.01**2000 > 1e8, says="(a) 3. (b) $$\\tfrac34$$. (c) 2. (d) 0. (e) No limit. (f) 1. (g) 0. (h) $$\\tfrac12$$.")
    a(2, _all(((math.sqrt(101) - 10, "0.0499"), ((10**8 + 1) / 10100, "9901"), (math.cos(0.1), "0.9950"))) and F(10001, 200) == F("50.005") and str(10**12 // 7) == "142857142857" and [round(math.sin(k * math.pi / 2)) for k in range(1, 9)] == [1, 0, -1, 0, 1, 0, -1, 0] and [F(k) ** ((-1) ** k) for k in range(1, 7)] == [1, 2, F(1, 3), 4, F(1, 5), 6] and [F(1 + (-1) ** k, k) for k in range(1, 7)] == [0, 1, 0, F(1, 2), 0, F(1, 3)], says="(a) Diverges. (b) Diverges. (c) Diverges, unbounded. (d) 0. (e) 0. (f) Diverges. (g) Goes to ∞. (h) 1.")
    n = 10000
    a(3, _all((((1 + 3 / n) ** n, "20.0765"), ((1 - 2 / n) ** n, "0.13531"), ((1 + 1 / n) ** math.sqrt(n), "1.01005"), ((n / (n + 1)) ** n, "0.36790"), (((n + 2) / (n - 1)) ** n, "20.0825"), ((1 - 1 / n**2) ** n, "0.99990"), (1.1**100, "13781"), (math.e**3, "20.0855"), (math.e**-2, "0.1353"), (1 / math.e, "0.3679"))) and abs((1 + 1 / 10**7) ** (3 * 10**7) - math.e**3) < 1e-4, says="(a) $$e^3$$. (b) $$e^{-2}$$. (c) $$e^3$$. (d) 1. (e) ∞. (f) $$\\tfrac1e$$. (g) $$e^3$$. (h) 1.")
    a(4, math.sqrt(10**8 + 1) - 10**4 < 1e-4 and all(0 < 1 / k for k in (1, 10**9)) and (-1) ** 2 == 1 and [(-1) ** k for k in (1, 2, 3)] == [-1, 1, -1], says="(a) True. (b) False. (c) False. (d) True. (e) False. (f) True. (g) False. (h) True. (i) True. (j) False.")
    mars = _kepler(2.0, 0.0934, 40)
    h1, h2 = _kepler(1.0, 0.967, 600), _kepler(2.0, 0.967, 600)
    first = lambda h: next(i for i, v in enumerate(h) if abs(v - h[-1]) < 1e-6)
    a(5, _all(((mars[1], "2.084928"), (mars[2], "2.081325"), (mars[3], "2.081490"), (mars[4], "2.081483"), (math.sin(2), "0.909297"), (math.log(1e-6), "-13.816"), (math.log(0.967), "-0.03356"), (-13.816 / -0.03356, "411.7"), (h1[-1], "1.9114"), (h2[-1], "2.5440"), (abs(math.cos(1.9114)), "0.3341"), (abs(math.cos(2.5440)), "0.8267"), (0.967 * 0.3341, "0.323"), (0.967 * 0.8267, "0.799"), (abs(mars[1] - mars[-1]), "0.0034"), (abs(mars[2] - mars[-1]), "0.00016"), (abs(mars[3] - mars[-1]), "0.0000072"), (0.0934**2, "0.0087"), (0.0934**3, "0.00081"), (0.0934**4, "0.000076"), (math.sin(2.081483), "0.872409"), (2 + 0.0934 * 0.872409, "2.081483"))) and 6.15e-8 < 0.0934**7 < 6.25e-8 and 5.75e-9 < 0.0934**8 < 5.85e-9 and 0.967**412 <= 1e-6 < 0.967**411 and first(h1) == 12 and first(h2) == 58 and 1.25e-6 < 0.323**12 < 1.35e-6 and 2.15e-6 < 0.799**58 < 2.25e-6 and all(abs(mars[k] - mars[-1]) <= 0.0934 ** (k + 1) for k in range(8)), says="(a) 2.084928, 2.081325, 2.081490, 2.081483. (b), (c) The gap shrinks at least by the factor e per step, and seven steps guarantee $$10^{-8}$$ for Mars. (d) 411 steps, and no contradiction: the guarantee covers the worst M. (e) The factor is about $$e\\,\\lvert \\cos E^* \\rvert$$, which is 0.323 and 0.799. The rule is slowest at the nearest and the farthest point of the orbit.")
    m = 10000
    z = (1 - 1 / m) ** 7000
    a(6, _all(((z, "0.496568"), (math.exp(-0.7), "0.4966"), (math.exp(-0.7) * (1 - 1 / m) ** 0.7, "0.49655"), (math.exp(-0.7), "0.49659"), (0.5034**7, "0.0082"), ((1 - z) ** 7, "0.008196"), (1 / 0.0082, "122"), (math.exp(-1.4), "0.2466"), (0.7534**7, "0.138"), (math.exp(-0.6), "0.5488"), (0.4512**3, "0.092"))) and all((1 - 1 / k) / math.e < c(k) < 1 / math.e for k in (2, 10, 10000)) and close(z, c(m) ** 0.7), says="(a) $$z = c_m^{\\,0.7} \\approx e^{-0.7} = 0.4966$$. (b) The estimate is off by less than one part in ten thousand. (c) 0.0082. (d) It converges to $$\\left(1 - e^{-0.7}\\right)^7$$: only the bits per item and k matter. (e) 13.8% with k = 7 against 9.2% with k = 3.")
    s7 = lambda k: sum(k / (k * k + j) for j in range(1, k + 1))
    a(7, [round(2 + 0.1 * 3**k, 1) for k in range(6)] == [2.1, 2.3, 2.9, 4.7, 10.1, 26.3] and _all(((0.99**1024, "0.00003"), (s7(10), "0.9486"), (s7(100), "0.9950"), (10 / 11, "0.9091"), (100 / 101, "0.9901"), (10000 / 10001, "0.9999"), (0.99**4, "0.9606"), (0.99**16, "0.8515"))) and all(k / (k + 1) <= s7(k) <= k * k / (k * k + 1) for k in (3, 50, 400)), says="(a) The sequence goes to ∞, since the gap to 2 triples at every step. (b) The limit is 0. (c) The limit is 1. (d) The limit is 1, which is at least 1 and not greater than 1.")
    norm = lambda p: (3**p + 4**p) ** (1 / p)
    a(8, norm(1) == 7 and norm(2) == 5 and 3**10 + 4**10 == 1107625 and _all(((norm(4), "4.2846"), (norm(10), "4.0220"), (norm(8) / 4, "1.0120"), (norm(9) / 4, "1.0081"), (math.log(2) / math.log(1.01), "69.7"), (2 ** (1 / 69), "1.01010"), (2 ** (1 / 70), "1.00995"), (4 * 2**0.1, "4.287"))) and norm(8) / 4 > 1.01 >= norm(9) / 4 and all(4 <= norm(p) <= 4 * 2 ** (1 / p) for p in range(1, 60)), says="(a) 7, 5, 4.2846 and 4.0220. (b), (c) Squeeze between M and $$M \\cdot \\sqrt[p]{k}$$. (d) From p = 9 for (3, 4) and from p = 70 for (4, 4): a tie slows the approach.")
    hsum, cs = 0.0, {}
    for k in range(1, 10**6 + 1):
        hsum += 1 / k
        if k <= 300 or k in (1000, 10**6):
            cs[k] = hsum - math.log(k)
    a(9, _all(((cs[10], "0.6264"), (cs[100], "0.5822"), (cs[1000], "0.5777"), (cs[10**6], "0.5772"), (math.log(1e6), "13.816"), (math.log(1e9), "20.723"), (math.log(1e12), "27.631"), (math.log(1000), "6.91"), (13.816 + 0.577, "14.39"), (20.723 + 0.577, "21.30"), (27.631 + 0.577, "28.21"), (hsum, "14.39"))) and cs[1] == 1 and all(0 < cs[k + 1] < cs[k] for k in range(1, 300)) and 1.4e43 < math.exp(99.4228) < 1.6e43 and 4.5e26 < 1.5e34 / 3.156e7 < 5.2e26, says="(a) The sums have no limit, and the stopping rule cannot tell. (b), (c) See above. (d) $$H_n \\approx \\ln n + 0.5772$$, which gives 14.39, 21.30 and, for $$10^{-12}$$, 28.21. (e) About $$1.5 \\cdot 10^{43}$$ terms, some $$5 \\cdot 10^{26}$$ years.")
    a(10, _all(((lo(100), "2.704814"), (lo(200), "2.711517"), (lo(1000), "2.716924"), (math.e - lo(100), "0.013468"), (math.e - lo(200), "0.006765"), (math.e - lo(1000), "0.001358"), (0.013468 / 0.006765, "1.99"), (0.013468 / 0.001358, "9.9"), (100 * 0.013468, "1.35"), (math.e / 2, "1.359"), (2.718282 - 2.718220, "0.000062"), (0.006765 / 0.000062, "109"), (1e-15 / 2.2204e-16, "4.504"), (math.exp(1.1102), "3.0350"), (math.exp(0.99989), "2.7180"), (math.exp(1.00011), "2.7186"))) and close(2 * 2.711517 - 2.704814, 2.718220) and 2.7e6 < 1.359 / 0.0000005 < 2.75e6 and (1 + 1e-16) ** 1e16 == 1.0 and abs((1 + 1e-15) ** 1e15 - 3.03503521) < 1e-6 and abs((1 + 1e-12) ** 1e12 - 2.7185235) < 1e-5 and abs((1 + 1e-8) ** 1e8 - 2.7182818) < 1e-7 and 1.3e-8 < math.e / 2e8 < 1.4e-8, says="(a) The error is about $$\\tfrac{1.36}{n}$$, so n must be about 2.7 million. (b) $$2a_{200} - a_{100} = 2.718220$$, with the error 0.000062. (c) The machine cannot hold a base so close to 1: it stores 1 for $$10^{16}$$ and $$1 + 1.1102 \\cdot 10^{-15}$$ for $$10^{15}$$. (d) Further out is better only up to a point. Beyond it, change the sequence.")
    fact = [math.factorial(k) for k in range(14)]
    ss = [sum(1 / fact[j] for j in range(k + 1)) for k in range(14)]
    a(11, _all(((ss[10], "2.7182818011"), (ss[3], "2.6667"), (ss[5], "2.7167"))) and fact[10] == 3628800 and 2.7e-8 < 1 / 36288000 < 2.8e-8 and 2.7e-8 < math.e - ss[10] < 2.8e-8 and all(0 < math.e - ss[k] < 1 / (k * fact[k]) for k in range(1, 13)) and all(lo(k) <= ss[min(k, 13)] + 1e-12 for k in range(1, 60)) and all(fact[k] >= 2 ** (k - 1) for k in range(1, 14)) and all(k * (k + 2) < (k + 1) ** 2 for k in range(1, 50)) and all(fact[7] % fact[k] == 0 for k in range(8)), says="(a) to (c) The sums rise, stay below 3, and their limit is e. (d) The error of $$s_n$$ is below $$\\tfrac{1}{n \\cdot n!}$$, which is $$2.8 \\cdot 10^{-8}$$ for n = 10. (e) A fraction $$\\tfrac{p}{q}$$ would put a whole number strictly between 0 and 1.")
    warm = [30, 25, 22, 21] + [20] * 96
    a(12, [F(sum((-1) ** k for k in range(1, j + 1)), j) for j in range(1, 7)] == [-1, 0, F(-1, 3), 0, F(-1, 5), 0] and F(sum(warm[:10]), 10) == F("21.8") and F(sum(warm), 100) == F("20.18") and F(18, 1801) < F(1, 100) <= F(18, 1800) and 10 + 5 + 2 + 1 == 18, says="(a) −1, 0, $$-\\tfrac13$$, 0, $$-\\tfrac15$$, 0, with the limit 0. (b) See the proof. (c) 21.8 and 20.18, and within 0.01 only from n = 1,801 on. (d) An average can hide a flip, and it forgets a bad start slowly.")
    two = _lake(2.0, 0.2, 6)
    four, near = _lake(4.0, 0.2, 40), _lake(4.0, 0.2000001, 40)
    sn = lambda t: math.sin(t) ** 2
    a(13, 1 - 1 / 0.8 == -0.25 and close(two[1], 0.32) and close(two[2], 0.4352) and _all(((two[3], "0.49160"), (two[4], "0.4998589"), (two[5], "0.49999996"), (0.5 - two[2], "0.065"), (0.5 - two[3], "0.0084"), (0.5 - two[4], "0.00014"), (0.5 - two[5], "0.00000004"), (sn(math.pi / 5), "0.3455"), (sn(2 * math.pi / 5), "0.9045"), (sn(math.pi / 7), "0.1883"), (sn(2 * math.pi / 7), "0.6113"), (sn(4 * math.pi / 7), "0.9505"), (4 * 0.3455 * 0.6545, "0.9045"), (2 * 0.4352 * 0.5648, "0.4916019"), (0.5 - 0.6**8 / 2, "0.4916019"), (0.6**8 / 2, "0.0083981"), (math.log2(8e6), "23"), (0.8**5, "0.33"))) and all(close(two[k], 0.5 - 0.6 ** (2**k) / 2, abs_=1e-12) for k in range(7)) and all(close(4 * sn(t) * (1 - sn(t)), sn(2 * t)) for t in (0.3, 1.1, 2.5)) and close(2 * math.sqrt(0.2) * math.sqrt(0.8), 0.8) and close(1e-7 / 0.8, 1.25e-7) and all(close(four[k], sn(2**k * math.asin(math.sqrt(0.2))), abs_=1e-6) for k in range(12)) and abs(four[15] - near[15]) < 0.001 and abs(four[20] - near[20]) > 0.05 and 2**50 > 1e15, says="(a) The share goes to 0, and the formula gives a meaningless negative level. (b) $$x_n = \\tfrac12 - \\tfrac12 \\cdot 0.6^{2^n}$$: the correct digits double at every step. (c) Each summer doubles the angle. (d) A flip between 0.3455 and 0.9045, and a round of three: 0.1883, 0.6113, 0.9505. (e) After about 23 summers. Each summer of forecast costs one more binary digit of the start.")
    # the paper
    lg = math.log2
    wins = sum(math.comb(100, w) * 0.6**w * 0.4 ** (100 - w) for w in range(56))
    a("the paper", _all(((1.2**10, "6.19"), (0.6**10, "0.0060"), (1.2**50, "9100"), (lg(1.2), "0.26303"), (lg(0.8), "-0.32193"), (lg(1.4), "0.48543"), (lg(0.6), "-0.73697"), (0.6 * 0.26303 - 0.4 * 0.32193, "0.02905"), (0.6 * 0.48543 - 0.4 * 0.73697, "-0.00353"), (_kelly(0.2), "0.02905"), (_kelly(0.4), "-0.00353"), (1 / 0.02905, "34"), (1 / 0.00353, "283"), (_kelly(0.1), "0.02170"), (_kelly(0.3), "0.02128"), (0.4 * lg(0.4), "-0.52877"), (0.6 * lg(0.6), "-0.44218"), (1 - 0.52877 - 0.44218, "0.02905"), (1.2**60 * 0.8**40, "7.49"), (2**2.905, "7.49"), (1.2**55 * 0.8**45, "0.986"), (wins, "0.18"), (0.02905 - 0.02170, "0.00735"), (1 / 0.00735, "136"))) and close(0.6 * 1.4 + 0.4 * 0.6, 1.08) and 8.05e-12 < 0.6**50 < 8.15e-12 and 8.25e7 < 1.2**100 < 8.35e7 and 6.45e-23 < 0.6**100 < 6.55e-23 and 1.2**56 * 0.8**44 > 1 and 0.389 < 0.3894 < 0.39 and _kelly(0.389) > 0 > _kelly(0.39), says="$$1.2^{60} \\cdot 0.8^{40} = 7.49$$")
    a("the paper, a weaker wire", _all(((lg(1.1), "0.137504"), (lg(0.9), "-0.152003"), (lg(1.2), "0.263034"), (lg(0.8), "-0.321928"), (lg(0.55), "-0.862496"), (lg(0.45), "-1.152003"), (0.55 * 0.137504, "0.07563"), (0.45 * 0.152003, "0.06840"), (0.07563 - 0.06840, "0.00723"), (1 / 0.00723, "138"), (0.45 * 1.152003, "0.51840"), (0.55 * 0.862496, "0.47437"), (1 - 0.51840 - 0.47437, "0.00723"), (0.55 * 0.263034, "0.14467"), (0.45 * 0.321928, "0.14487"), (_kelly(0.2, 0.55), "-0.00020"), (0.55**10, "0.0025"), (1 / 0.0025, "400"))) and close(0.55 * 1.2 + 0.45 * 0.8, 1.02) and 4500 < -1 / _kelly(0.2, 0.55) < 5500 and close(2 * 0.55 - 1, 0.1) and 3.9 < _kelly(0.2) / _kelly(0.1, 0.55) < 4.1, says="&= 0.14467 - 0.14487 = -0.00020 \\end{aligned}$$")
