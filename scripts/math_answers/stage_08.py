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
