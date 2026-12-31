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
    a("the three-digit roots", _all((((-3.34 + math.sqrt(0.0292)) / 2.44, "-1.299"), ((-3.34 - math.sqrt(0.0292)) / 2.44, "-1.439"), (math.sqrt(0.1), "0.316"), ((-3.34 + 0.316) / 2.44, "-1.239"), ((-3.34 - 0.316) / 2.44, "-1.498"))), says="they come out as −1.239 and −1.498")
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


# ----- 8.6 orders of growth -----


def _e(x, mantissa, exp):
    """True when x is mantissa times 10 to the exp, to the digits shown."""
    if isinstance(x, int):
        return rounds_to(F(x) / F(10) ** exp, mantissa)
    return rounds_to(x / 10.0**exp, mantissa)


def _trips(n):
    return math.factorial(n) // 2


def _held_karp(n):
    return n * n * 2**n


def _reach(cost, start, speed):
    """The largest n whose cost is at most speed times the cost at start."""
    n = start
    while cost(n + 1) <= speed * cost(start):
        n += 1
    return n


def _stirling_formula(n):
    return math.sqrt(2 * math.pi * n) * (n / math.e) ** n


def _pairings(n):
    """The number of ways to split n things into pairs, n even."""
    out = 1
    for k in range(n - 1, 0, -2):
        out *= k
    return out


def _tie_log10(n, p):
    """log10 of the chance that 2n voters, each saying yes with the chance p, end in a tie."""
    return (math.lgamma(2 * n + 1) - 2 * math.lgamma(n + 1) + n * math.log(p * (1 - p))) / math.log(10)


def _primes_up_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return sieve


@page(S + "orders-of-growth/")
def _(a):
    year = 365.25 * 86400
    sec = lambda steps: steps / 1e9
    a("opening table", _trips(10) == 1814400 and _trips(12) == 239500800 and _e(_trips(15), "6.5", 11) and _e(_trips(20), "1.2", 18) and _e(_trips(25), "7.8", 24) and _held_karp(10) == 102400 and _held_karp(12) == 589824 and _held_karp(15) == 7372800 and _e(_held_karp(20), "4.2", 8) and _e(_held_karp(25), "2.1", 10) and _all(((sec(_trips(10)), "0.002"), (sec(_trips(12)), "0.24"), (sec(_trips(15)) / 60, "11"), (sec(_trips(20)) / year, "39"), (sec(_trips(25)) / year / 1e6, "246"), (sec(_held_karp(10)), "0.0001"), (sec(_held_karp(12)), "0.0006"), (sec(_held_karp(15)), "0.007"), (sec(_held_karp(20)), "0.4"), (sec(_held_karp(25)), "21"))), says="| 25 | 7.8 · 10²⁴ | 246 million years | 2.1 · 10¹⁰ | 21 s |")
    a("opening, the faster machine", _trips(14) / 1e12 <= sec(_trips(12)) < _trips(15) / 1e12 and rounds_to(sec(_held_karp(40)) / 86400, "20") and 1.3e5 <= sec(_held_karp(60)) / year < 1.35e5 and 25 * 25 / 1e9 < 1e-6, says="it manages 14 stops instead of 12")
    q = lambda n: F(2 * _held_karp(n), math.factorial(n))
    a("step 1", _all(((q(5), "13.3"), (q(8), "0.81"), (q(10), "0.056"), (q(12), "0.0025"), (q(15), "0.000011"))) and _e(q(20), "3.4", -10) and q(7) > 1 > q(8), says="| B divided by A | 13.3 | 0.81 | 0.056 | 0.0025 | 0.000011 | 3.4 · 10⁻¹⁰ |")
    a("step 2, the ladder in numbers", _all(((math.log2(10), "3.3"), (math.log2(100), "6.6"), (math.log2(1000), "10.0"), (10 * math.log2(10), "33"), (100 * math.log2(100), "664"), (1000 * math.log2(1000), "9966"), (1 / math.log(2), "1.4427"), (math.log(2), "0.69"))) and _e(2**100, "1.3", 30) and _e(2**1000, "1.1", 301) and _e(math.factorial(10), "3.6", 6) and _e(math.factorial(100), "9.3", 157) and _e(math.factorial(1000), "4.0", 2567), says="| 1,000 | 10.0 | 9,966 | 10⁶ | 10⁹ | 1.1 · 10³⁰¹ | 4.0 · 10²⁵⁶⁷ |")
    late = lambda n: math.log(n) ** 3 / math.sqrt(n)
    big = lambda n: n * math.log(1.01) - 100 * math.log(n)
    a("step 2, how late", _all(((late(10), "3.9"), (late(1000), "10.4"), (late(10**6), "2.6"), (late(10**7), "1.3"), (late(10**8), "0.63"), (late(10**10), "0.12"))) and late(2.4e7) > 1 > late(2.5e7) and 10.7 < late(math.e**6) < 11 and big(117308) < 0 < big(117309) and all(big(n) > 0 for n in range(117309, 130000, 97)) and 506.5 < 117309 * math.log10(1.01) < 507.5 and 0.01 * math.log(10) * 281 < math.log(math.log(10) * 281) + 0.01 and 0.01 * math.log(10) * 282 > math.log(math.log(10) * 282), says="| $$(\\ln n)^3$$ divided by $$\\sqrt n$$ | 3.9 | 10.4 | 2.6 | 1.3 | 0.63 | 0.12 |")
    st = _stirling_formula
    root = lambda n: math.sqrt(n * n + n) - n - 0.5
    harm = lambda n: sum(1 / k for k in range(1, n + 1))
    a("step 3", _all(((st(5), "118.02"), (math.factorial(5) / st(5), "1.0168"), (120 - st(5), "1.98"), (st(10), "3598696"), (math.factorial(10) / st(10), "1.0084"), (math.factorial(10) - st(10), "30104"), (math.factorial(20) / st(20), "1.0042"), (-root(10), "0.012"), (-root(100), "0.0012"), (-root(1000), "0.00012"), (harm(10) / math.log(10), "1.27"), (harm(1000) / math.log(1000), "1.08"), (harm(10**6) / math.log(10**6), "1.04"))) and _e(math.factorial(20), "2.4329", 18) and _e(st(20), "2.4228", 18) and _e(math.factorial(20) - st(20), "1.0", 16), says="| 20 | 2.4329 · 10¹⁸ | 2.4228 · 10¹⁸ | 1.0042 | 1.0 · 10¹⁶ |")
    f4 = lambda n: 3 * n * n + 5 * n + 20
    a("step 4", all(f4(n) <= 28 * n * n for n in range(1, 500)) and all(f4(n) <= 4 * n * n for n in range(8, 500)) and f4(7) > 4 * 49 and all(f4(n) >= 3 * n * n for n in range(1, 500)) and all(n <= (2 + math.sin(n)) * n <= 3 * n for n in range(1, 2000)), says="The witnesses are C = 28 and N = 1.")
    t5 = lambda n: (3 * n * n + 7 * n) * (math.log2(n) + 5) + 40 * n * n
    a("step 5", abs(t5(10**12) / (3 * 10**24 * math.log2(10**12)) - 1) < 0.5 and abs(t5(10**150) / (3e300 * math.log2(10**150)) - 1) < 0.04 and 4 * 39**2 < 30 * 39 * math.log2(39) and 4 * 40**2 > 30 * 40 * math.log2(40) and close(2 ** (2 * 7), 4**7) and close(math.log(7**100), 100 * math.log(7)), says="near n = 40. Below 40 the \"negligible\" term is the larger one.")
    one = lambda h: ((2 + h) ** 3 - 8) / h
    sym = lambda h: ((2 + h) ** 3 - (2 - h) ** 3) / (2 * h)
    a("step 6", all(close(one(h), 12 + 6 * h + h * h, 1e-7) and close(sym(h), 12 + h * h, 1e-7) for h in (0.5, 0.1, 0.01)) and rounds_to(one(0.01) - 12, "0.0601") and rounds_to(sym(0.01) - 12, "0.0001") and math.ceil(math.log(1e-10) / math.log(0.5)) == 34 and 0.6 ** (2**5) / 2 > 1e-10 > 0.6 ** (2**6) / 2 and 1e10 / math.log(10) > 4e9, says="At h = 0.01 that is 0.0601 against 0.0001.")
    a("the derivation", all(math.exp(x) >= 1 + x for x in (-5, -1, -0.1, 0, 0.1, 1, 5)) and all(math.exp(x) / x**2 > x / 27 for x in (0.5, 1, 3, 10, 50)) and all(0 <= math.exp(h) - 1 - h <= h * h / (1 - h) <= 2 * h * h + 1e-15 for h in (-0.5, -0.1, 0.01, 0.1, 0.5)) and rounds_to(math.exp(0.1) - 1.1, "0.00517") and rounds_to(2 * 0.1**2, "0.02"), says="At h = 0.1 the true error is 0.00517 and the bound says 0.02.")
    ratio = lambda n: F(2 * (n + 1), n * n)
    a("example 1", all(n * n <= 2**n for n in range(4, 200)) and ratio(3) == F(8, 9) and all(q(n + 1) < q(n) for n in range(3, 60)) and all(close(q(n + 1) / q(n), float(ratio(n))) for n in range(1, 30)) and _all(((q(1), "4"), (q(2), "16"), (q(3), "24"), (q(4), "21.3"), (q(5), "13.3"), (25 * math.sqrt(1000), "790.6"), ((34 / 25) ** 2 * 2**9, "947"), ((35 / 25) ** 2 * 2**10, "2007"), ((34 / 25) ** 2, "1.8496"))) and _reach(lambda n: n * n, 25, 1000) == 790 and _reach(_held_karp, 25, 1000) == 34 and _reach(_trips, 15, 1000) == 17 and 16 * 17 == 272 and 16 * 17 * 18 == 4896 and _reach(_held_karp, 25, 10**9) == 52 and _reach(_trips, 15, 10**9) == 22 and 789000 < 25 * math.sqrt(1e9) < 791000, says="Method B reaches 52, and method A reaches 22.")
    tie = lambda n: math.comb(2 * n, n) / 4**n
    a("example 2", _all(((tie(5), "0.2461"), (1 / math.sqrt(5 * math.pi), "0.2523"), (5 * math.pi, "15.708"), (50 * math.pi, "157.08"), (tie(50), "0.07959"), (1 / math.sqrt(50 * math.pi), "0.07979"), (math.sqrt(math.pi * 500000), "1253.3"), (1 / math.sqrt(math.pi * 500000), "0.000798"), (0.51 * 0.49, "0.2499"), (4 * 0.51 * 0.49, "0.9996"), (-200 / math.log(10), "-86.9"))) and _e(math.comb(100, 50), "1.00891", 29) and _e(2**100, "1.26765", 30) and math.comb(10, 5) == 252 and abs(10 ** _tie_log10(500000, 0.5) * math.sqrt(math.pi * 500000) - 1) < 1e-5 and -90.5 < _tie_log10(500000, 0.51) < -89.5 and 2.4 < (1 / math.sqrt(5 * math.pi) / tie(5) - 1) * 100 < 2.6 and 0.24 < (1 / math.sqrt(50 * math.pi) / tie(50) - 1) * 100 < 0.26 and 790 < 0.000798 / 1e-6 < 810, says="$$P_n \\approx \\frac{1}{\\sqrt{\\pi \\cdot 500{,}000}} = \\frac{1}{1253.3} = 0.000798$$")
    G, ms, mm, ds, dm, r = 6.674e-11, 1.989e30, 7.342e22, 1.496e11, 3.844e8, 6.371e6
    ps, pm = G * ms / ds**2, G * mm / dm**2
    xs, xm = r / ds, r / dm
    exact = lambda x: (2 * x - x * x) / (1 - x) ** 2
    a("example 3", _e(ps, "5.931", -3) and _e(pm, "3.316", -5) and _all(((ps / pm, "179"), (xm, "0.016574"), (xs, "0.0000426"), (2 * xm, "0.033148"), (xm * xm, "0.000275"), ((1 - xm) ** 2, "0.967127"), (exact(xm), "0.033990"), (1.5 * xm, "0.025"), ((2 * ps * xs) / (2 * pm * xm), "0.46"), (ds / dm, "389"), (ms / mm / 1e6, "27"), (1 / 0.46, "2.2"), (150 * xs, "0.006"))) and _e(2 * pm * xm, "1.099", -6) and _e(2 * 5.931e-3 * 0.0000426, "5.05", -7) and 151000 < 389**2 < 151500 and 0.024 < exact(xm) / (2 * xm) - 1 < 0.026 and all(abs(exact(x) - 2 * x) <= 4 * x * x for x in (0.1, 0.05, 0.0166, 1e-4)) and all(abs((2 * x + x * x) / (1 + x) ** 2 - (2 * x - 3 * x * x)) < 5 * x**3 for x in (0.05, 0.0166, 1e-3)), says="**Answer:** the Moon, by the factor $$\\tfrac{1}{0.46} = 2.2$$, although the Sun pulls 179 times as hard.")
    v = [3 * math.log(100), math.log(100) ** 5, 10, 100, 10000, 100 * math.log(100), 1000, 1.1**100, 3**50, math.factorial(100)]
    cross = lambda fn: next(n for n in range(100, 10**6) if math.log(n) ** 5 < fn(n))
    a(1, _all(((v[0], "13.8"), (v[1], "2071"), (v[5], "461"), (v[7], "13781"))) and _e(v[8], "7.2", 23) and _e(v[9], "9.3", 157) and v[1] > max(v[2], v[3], v[5], v[6]) and v[1] < v[4] and 370 < cross(lambda n: n**1.5) < 390 and 5400 < cross(lambda n: n * math.log(n)) < 5600 and 320000 < cross(lambda n: n) < 340000 and math.log(3e15) ** 5 > math.sqrt(3e15) and math.log(4e15) ** 5 < math.sqrt(4e15) and close(2 ** math.log2(37), 37) and close(3 ** (10 / 2), math.sqrt(3) ** 10), says="the order shown. $$2^{\\log_2 n}$$ and $$100\\,n$$ are of the same order: one is n and the other a hundred times n.")
    a(2, all(7 * n * n + 3 * n + 10 <= 20 * n * n for n in range(1, 300)) and 7 + 3 + 10 == 20 and 700 + 30 + 10 == 740 and 2 ** (9 + 3) == 8 * 2**9 and rounds_to(1 / math.log10(2), "3.3219") and math.log(3) >= 1 > math.log(2) and _e(1e6**1.01, "1.15", 6) and _e(1e6 * math.log(1e6), "1.38", 7), says="(a) true, (b) false, (c) true, (d) false, (e) true, (f) true and false, (g) false, (h) false.")
    n3 = 1000
    a(3, _all(((1 + 3 / n3, "1.003"), ((1 + 1 / n3) ** 2, "1.002"), (math.log(n3 * n3 + n3), "13.816510"), (2 * math.log(n3), "13.815511"), (math.log(n3 * n3 + n3) / (2 * math.log(n3)), "1.00007"), (1 - 1 / n3, "0.999"), (math.exp(1 / n3), "1.001"), (math.sqrt(n3 * n3 + n3) - n3, "0.499875"))), says="yes for (a), (b), (e), (f), (g) and (h). For (c) no, but Θ. For (d) no, and not Θ.")
    err = lambda h: math.sqrt(1 + h) - 1 - h / 2
    a(4, _e(math.exp(-100), "3.7", -44) and _all(((0.01 * math.log(100), "0.046"), (math.sqrt(1.02), "1.0099505"), (1 / 1.1, "0.909091"), (1 / 1.1 - 0.9, "0.0091"), (0.91 - 1 / 1.1, "0.0009"))) and all(abs(err(h)) <= h * h / 2 and err(h) <= 0 for h in (-0.9, -0.3, 0.02, 0.5, 3)) and 1.0098 < math.sqrt(1.02) < 1.01 and all(close(1 / (1 + h) - (1 - h), h * h / (1 + h)) and close(1 / (1 + h) - (1 - h + h * h), -(h**3) / (1 + h)) for h in (0.1, 0.3)), says="(a) as shown. (b) $$C = \\tfrac12$$. (c) 1.01, at most 0.0002 too large. (d) The second, with an error of the order $$h^3$$ against $$h^2$$. (e) True but weaker, and false.")
    m32 = 2**32
    pairs = 100000 * 99999 // 2
    none = lambda n, m: math.exp(sum(math.log1p(-k / m) for k in range(1, n)))
    a(5, m32 == 4294967296 and _all(((pairs / m32, "1.164"), (100000 / m32, "0.0000233"), (math.sqrt(2 * 365), "27"), (math.sqrt(2 * m32), "92682"), (math.exp(-1.164), "0.312"), (253 / 365, "0.693"), (12167 / 399675, "0.030"), (math.exp(-0.723), "0.485"), (math.exp(-0.693), "0.500"), (none(100000, m32), "0.31219"), (none(23, 365), "0.4927"), (math.sqrt(2), "1.41"))) and _e(math.sqrt(2 * 2.0**64), "6.1", 9) and _e(math.sqrt(2 * 2.0**122), "3.3", 18) and 2**20 == 1048576 and 23**3 == 12167 and 3 * 365**2 == 399675 and 23 * 22 // 2 == 253 and 1e15 / (3 * m32**2) < 0.00002 and 49000 < (pairs / m32) / (100000 / m32) < 51000, says="(a) $$\\tfrac{n\\,(n-1)}{2} \\sim \\tfrac{n^2}{2}$$. (b) 1.164 clashes expected. (c) $$n = \\sqrt{2m}$$: 27, 92,682, 6.1 · 10⁹ and 3.3 · 10¹⁸. (d) 20 bits. (e) 0.312 for the service, and about 0.49 for the birthdays.")
    a(6, 1600 * 512 == 819200 and 40 * 512**2 == 10485760 and rounds_to(10485760 / 819200, "12.8") and 4096**2 * 512 == 8589934592 and 4096 * 512**2 == 1073741824 and 8589934592 // 1073741824 == 8 and 512**2 == 262144 and _e(4096**2 * 512, "8.6", 9) and _e(4096 * 512**2, "1.07", 9), says="(a) $$\\tfrac{n}{d}$$, below 1 when n is below d. (b) 12.8 times cheaper at n = 40, 8 times dearer at n = 4,096. (c) Ceilings only. The sentence needs Θ and about equal constants. Both are roughly true for the comparing, and not for the whole layer, which also costs a multiple of $$n\\,d^2$$. (d) Bounded by a constant, and k is a variable of the table. (e) Times 4 and times 2. Cheaper when r is below n.")
    a(7, 100 * 101 // 2 == 5050 and 1000**2 + 5000 == 1005000 and 1000**2 - 3000 == 997000 and all((n * n + 5 * n) - (n * n - 3 * n) == 8 * n for n in range(1, 50)) and close(2 ** (2 * math.log2(1000)), 1e6, 1e-9), says="(a) the constant grows with n; the sum is $$\\Theta(n^2)$$. (b) Differences are not safe; the difference is 8n. (c) O is only a ceiling. (d) A constant factor may not be taken through an exponential.")
    sieve = _primes_up_to(2 * 10**6)
    count = lambda x: sum(sieve[: x + 1])
    pi = {10**3: 168, 10**6: 78498, 10**9: 50847534}
    bare = lambda x: x / math.log(x)
    less = lambda x: x / (math.log(x) - 1)
    a(8, count(10**3) == 168 and count(10**6) == 78498 and count(2 * 10**6) - count(10**6) == 70435 and _all(((bare(10**3), "144.8"), (bare(10**6), "72382"), (bare(10**9), "48254942"), (168 / bare(10**3), "1.161"), (78498 / bare(10**6), "1.084"), (pi[10**9] / bare(10**9), "1.054"), (168 - bare(10**3), "23"), (78498 - bare(10**6), "6116"), (pi[10**9] - bare(10**9), "2592592"), (1 / math.log(10**3), "0.145"), (1 / math.log(10**6), "0.072"), (1 / math.log(10**9), "0.048"), (less(10**3), "169.3"), (less(10**6), "78030"), (less(10**9), "50701542"), (168 / less(10**3), "0.9925"), (78498 / less(10**6), "1.0060"), (pi[10**9] / less(10**9), "1.0029"), (300 * math.log(10), "691"), (150 * math.log(10), "345"), (100 / math.log(10), "43.4"), (math.log(10**6), "13.8"), (10**6 / 70435, "14.2"))), says="(a) quotients 1.161, 1.084, 1.054; the second kind. (b) About $$\\tfrac{1}{\\ln x}$$; beyond $$10^{43}$$. (c) Quotients 0.9925, 1.0060, 1.0029; also asymptotically equal. (d) About 345.")
    eps = 1e-16
    a(9, close(2 * math.sqrt(eps), 2e-8) and _e((6 * eps) ** (1 / 3), "8.4", -6) and _e(2 * (8.4e-6) ** 2 / 6, "2.4", -11) and all(h / 2 + 2 * eps / h >= 2 * math.sqrt(eps) - 1e-20 for h in (1e-6, 1e-7, 2e-8, 1e-9, 1e-10)) and all(bound >= shown for bound, shown in ((1e-8 / 2 + 2 * eps / 1e-8, 6.1e-9), (1e-10 / 2 + 2 * eps / 1e-10, 8.3e-8), (1e-12 / 2 + 2 * eps / 1e-12, 8.9e-5), (1e-10 / 6 + eps / 1e-5, 1.2e-11), (1e-12 / 6 + eps / 1e-6, 2.7e-11), (eps / 1e-8, 6.1e-9), (eps / 1e-10, 8.3e-8), (eps / 1e-12, 3.3e-5))) and abs((math.exp(0.01) - 1) / 0.01 - 1 - 0.005) < 2e-5 and abs((math.exp(0.01) - math.exp(-0.01)) / 0.02 - 1 - 1.7e-5) < 4e-7, says="(a) $$\\sim \\tfrac{h}{2}$$ and $$\\sim \\tfrac{h^2}{6}$$. (b) Rounding, of the order $$\\tfrac{\\varepsilon}{h}$$. (c) $$h = 2 \\cdot 10^{-8}$$, best error of the order $$\\sqrt\\varepsilon$$. (d) $$h = 8.4 \\cdot 10^{-6}$$, best error of the order $$\\varepsilon^{2/3}$$. (e) Only four digits are right.")
    leib = lambda n: 4 * sum((-1) ** k / (2 * k + 1) for k in range(n))
    poly = lambda n: n * math.sin(math.pi / n)
    a(10, _all(((leib(10), "3.041840"), (leib(100), "3.131593"), (leib(1000), "3.140593"), (math.pi - leib(10), "0.0998"), (math.pi - leib(100), "0.0100"), (math.pi - leib(1000), "0.0010"), (poly(6), "3.000000"), (poly(12), "3.105829"), (poly(24), "3.132629"), (poly(48), "3.139350"), (poly(96), "3.141032"), (math.pi - poly(6), "0.141593"), (math.pi - poly(12), "0.035764"), (math.pi - poly(24), "0.008964"), (math.pi - poly(48), "0.002242"), (math.pi - poly(96), "0.000561"), ((math.pi - poly(6)) * 36, "5.10"), ((math.pi - poly(12)) * 144, "5.15"), ((math.pi - poly(24)) * 576, "5.16"), ((math.pi - poly(48)) * 48**2, "5.17"), ((math.pi - poly(96)) * 96**2, "5.17"), (math.pi**3 / 6, "5.17"), (math.pi**3, "31"), (31 / 96**2, "0.0034"), (math.log10(4), "0.602"), (math.sqrt(5.17e10), "227376"))) and 6 * 2**15 < 227376 < 6 * 2**16 == 393216 and all(0 <= x - math.sin(x) <= x**3 for x in (0.01, 0.3, 0.785, 1.0)), says="(a) $$\\tfrac1n$$; $$\\tfrac{1}{n^2}$$; the error is squared. (b) 10¹⁰ terms; 16 doublings; 3 steps. (c) $$C = \\pi^3$$, N = 4. (d) $$\\Theta(4^{-k})$$: slow in n, fast in k.")
    quasi = lambda n: math.log(n) ** 2 / math.log(10)
    a(11, rounds_to(100 * math.log2(1000), "996.6") and rounds_to(100 / math.log(2), "144.3") and all(n**100 <= 2**n for n in range(1000, 1400)) and 996**100 > 2**996 and _e(math.exp(math.log(100) ** 2), "1.6", 9) and rounds_to(math.log(100) ** 2, "21.2") and rounds_to(quasi(10**6), "82.9") and rounds_to(10**6 * math.log10(2), "301030") and _e(2**100, "1.3", 30), says="(a) C = 1, N = 1000. (b) Proved: q lies strictly between all powers and all exponentials. (c) $$\\ln f$$ and $$e^f$$ serve.")
    h1024 = sum(1 / k for k in range(1, 1025))
    a(12, all(n ** (p + 1) / 2 ** (p + 1) <= sum(k**p for k in range(1, n + 1)) <= n ** (p + 1) for n in (1, 2, 7, 50) for p in (0, 0.5, 1, 2, 3.3)) and all(n * math.log(n) / 4 <= math.lgamma(n + 1) <= n * math.log(n) for n in range(4, 400)) and _all(((math.lgamma(101), "363.7"), (100 * math.log(100), "460.5"), (460.5 / 4, "115.1"), (h1024, "7.51"))) and 5 < h1024 <= 11 and sum(2**k for k in range(11)) == 2047 and all(c**n <= sum(c**k for k in range(n + 1)) <= c / (c - 1) * c**n for c in (1.5, 2, 3) for n in (1, 5, 20)), says="(a) $$\\Theta(n^{p+1})$$ with $$c = 2^{-(p+1)}$$, C = 1. (b) $$\\tfrac14 n \\ln n \\le \\ln(n!) \\le n \\ln n$$. (c) The upper half gives only $$\\tfrac12$$; the groups give $$\\Theta(\\log n)$$. (d) $$\\Theta(c^n)$$, $$\\Theta(n)$$, $$\\Theta(1)$$.")
    a(13, _all(((100 / 100**1.5, "0.1"), (101**2 / 101**1.5, "10.05"), (1 / 101, "0.0099"))), says="(a) false, (b) false, (c) false, (d) true, (e) true.")
    dfact = _pairings
    a("the paper", dfact(10) == 945 and dfact(20) == 654729075 and _e(dfact(30), "6.2", 15) and _e(dfact(40), "3.2", 23) and 40**4 == 2560000 and 30**4 == 810000 and 20**4 == 160000 and rounds_to(40**4 / 1e6, "2.6") and 0.9e10 < dfact(40) / 1e6 / year < 1.1e10 and all(dfact(n) >= (n / 2) ** (n / 4) for n in range(2, 80, 2)) and all(sum(1 for k in range(n - 1, 0, -2) if k >= n / 2) >= n / 4 for n in range(2, 200, 2)), says="| complete pairings | 945 | 654,729,075 | 6.2 · 10¹⁵ | 3.2 · 10²³ |")
    budget = 3.6e9
    a("the paper, an hour of computing", 50 * 25**3 == 2 * 25**4 and 50 * 20**3 == 400000 and 2 * 20**4 == 320000 and 50 * 416**3 <= budget < 50 * 417**3 and 2 * 205**4 <= budget < 2 * 206**4 and 50 * 4160**3 <= 1000 * budget < 50 * 4161**3 and 2 * 1158**4 <= 1000 * budget < 2 * 1159**4 and _all(((1000 ** (1 / 4), "5.6"), (50 * 416**3 / 1e9, "3.60"), (2 * 205**4 / 1e9, "3.53"), (2 * 206**4 / 1e9, "3.60"))) and dfact(20) <= budget < dfact(22) and dfact(24) <= 1000 * budget < dfact(26) and _e(dfact(20), "6.5", 8) and _e(dfact(22), "1.4", 10) and _e(dfact(24), "3.2", 11) and _e(dfact(26), "7.9", 12), says="**Answer:** (a) No. (b) From n = 26 on; the original, at n = 20. (c) 416 and 205 vertices, then 4,160 and 1,158. (d) 20 vertices, then 24.")


# ----- 8.7 continuity and the intermediate value theorem -----


def _halve(f, lo, hi, steps):
    """Bisection as the lesson does it: keep the half across which the sign changes. Returns the list of
    (middle, value there, new left end, new right end), one entry for each halving."""
    rows = []
    for _ in range(steps):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (f(lo) > 0):
            lo = mid
        else:
            hi = mid
        rows.append((mid, fm, lo, hi))
    return rows


def _post(x):
    return math.tan(x) - x


def _wien(x):
    return x - 5 + 5 * math.exp(-x)


def _brewery(q):
    return 1.5 * q - 9000 + (2000 if q >= 5000 else 0)


def _loan_exact(r):
    """The payment for 12,000 over 48 months, with exact fractions."""
    r = F(r)
    return 12000 * r / (1 - (1 + r) ** -48)


def _js_mix(t):
    """The Jensen-Shannon divergence between all sand at 0 and the shares 1 - t at 0, t at 1."""
    kl1 = math.log(1 / (1 - t / 2))
    kl2 = (1 - t) * math.log((1 - t) / (1 - t / 2)) + t * math.log(2)
    return (kl1 + kl2) / 2


@page(S + "continuity-and-the-intermediate-value-theorem/")
def _(a):
    pi = math.pi
    a("opening table", _all(((_post(1), "0.557"), (_post(2), "-4.185"), (_post(3), "-3.143"), (_post(4), "-2.842"), (_post(5), "-8.381"))), says="| tan x − x | 0.557 | −4.185 | −3.143 | −2.842 | −8.381 |")
    wrong = _halve(_post, 1.0, 2.0, 40)[-1][0]
    a("opening, what the program reported", rounds_to(wrong, "1.570796326795") and rounds_to(1.5708**2 * 7.8, "19.2") and 19.2 < 60, says="$$P = 1.5708^2 \\cdot 7.8 = 19.2 \\text{ kilonewtons}$$")
    root = _halve(_post, 4.0, 4.7, 50)[-1][0]
    a("opening, the handbook", rounds_to(root, "4.4934") and rounds_to(root**2, "20.19") and rounds_to(root**2 * 7.8, "157") and 2.5 < root**2 * 7.8 / 60 < 2.75 and rounds_to(1.5 * pi, "4.7124") and 4 < root < 1.5 * pi < 5, says="It gives $$x^2 = 20.19$$ and a buckling load of 157 kilonewtons.")
    d = lambda h: _post(4.4934 + h) - _post(4.4934)
    a("step 1, near the solution", _all(((d(0.001), "0.0203"), (d(0.0001), "0.0020"), (d(0.00001), "0.0002"))), says="| change of tan x − x | 0.0203 | 0.0020 | 0.0002 |")
    a("step 1, near the break", _all(((_post(pi / 2 - 0.001), "998"), (_post(pi / 2 - 0.0001), "9998"), (_post(pi / 2 - 0.00001), "99998"), (_post(pi / 2 + 0.001), "-1002"), (_post(pi / 2 + 0.0001), "-10002"), (_post(pi / 2 + 0.00001), "-100002"))), says="| value on the right | −1,002 | −10,002 | −100,002 |")
    a("step 5, cost of a decimal place", rounds_to(math.log2(10), "3.32") and 2**10 == 1024, says="$$\\log_2 10 = 3.32$$")
    a("step 5, the ends of the stretch", rounds_to(_post(4.7), "76.0") and close(_post(pi), -pi) and _post(4.0) < 0 < _post(4.7), says="At 4.7 it is 76.0.")
    rows = _halve(_post, 4.0, 4.7, 40)
    a("step 5, first five halvings", all(close(r[0], m) for r, m in zip(rows[:5], (4.35, 4.525, 4.4375, 4.48125, 4.503125))) and _all(((rows[0][1], "-1.712"), (rows[1][1], "0.749"), (rows[2][1], "-0.892"), (rows[3][1], "-0.232"), (rows[4][1], "0.206"))) and close(rows[4][2], 4.48125) and close(rows[4][3], 4.503125), says="| 5 | 4.503125 | 0.206 | 4.48125 and 4.503125 |")
    a("step 5, halvings 10 and 20", _all(((rows[9][0], "4.492871"), (rows[9][1], "-0.011"), (rows[9][2], "4.492871"), (rows[9][3], "4.493555"), (rows[19][0], "4.4934098"), (rows[19][1], "0.00001"), (rows[19][2], "4.4934092"), (rows[19][3], "4.4934098"))), says="| 20 | 4.4934098 | 0.00001 | 4.4934092 and 4.4934098 |")
    a("step 5, the post", rounds_to((rows[19][2] + rows[19][3]) / 2, "4.4934095") and rounds_to(0.7 / 2**21, "0.0000003") and rounds_to(root, "4.49341") and rounds_to(root**2, "20.1907") and rounds_to(20.1907 * 7.8, "157.5"), says="$$P = 20.1907 \\cdot 7.8 = 157.5 \\text{ kilonewtons}$$")
    ends = lambda lo, hi, n: tuple(_post(v) for v in _halve(_post, lo, hi, n)[-1][2:])
    good5, good10, good20 = ends(4.0, 4.7, 5), ends(4.0, 4.7, 10), ends(4.0, 4.7, 20)
    bad5, bad10, bad20 = ends(1.0, 2.0, 5), ends(1.0, 2.0, 10), ends(1.0, 2.0, 20)
    a("step 5, a zero that is none", _all(((good5[0], "-0.23"), (good5[1], "0.21"), (good10[0], "-0.011"), (good10[1], "0.003"), (good20[0], "-0.000006"), (good20[1], "0.000007"), (bad5[0], "119"), (bad5[1], "-45"), (bad10[0], "2065"), (bad10[1], "-2031"), (bad20[0] / 1e6, "3.2"), (bad20[1] / 1e6, "-1.6"))), says="| f at the two ends, between 1 and 2 | 119 and −45 | 2,065 and −2,031 | 3.2 million and −1.6 million | more than a million million in size |")
    a("step 5, the machine's spacing", rounds_to(math.ulp(4.5) * 1e16, "9"), says="$$9 \\cdot 10^{-16}$$ apart")
    lefts = sorted({r[2] for r in _halve(lambda x: x * x - 2, 1.0, 2.0, 5)} | {1.0})
    u, v = 3.5, 4.2
    a("where it comes from", lefts == [1.0, 1.25, 1.375, 1.40625] and close(math.tan(v) - math.tan(u), math.tan(v - u) * (1 + math.tan(u) * math.tan(v))), says="the left ends are 1, 1.25, 1.375, 1.40625 and so on")
    g0, big_r = 9.81, 6371.0
    a("example 1", rounds_to(g0 * (big_r - 3) / big_r, "9.8054") and rounds_to((big_r / (big_r + 3)) ** 2, "0.999059") and rounds_to(g0 * (big_r / (big_r + 3)) ** 2, "9.8008"), says="**Answer:** (a) continuous at the surface, with a kink; 9.8054 in the mine and 9.8008 on the mountain. (b) A jump of 9.81. (c) An infinite break.")
    w = _halve(_wien, 4.0, 5.0, 60)
    x_w = w[-1][0]
    b = 0.014388 / x_w
    a("example 2, the table and the halvings", _all(((_wien(1), "-2.161"), (_wien(2), "-2.323"), (_wien(3), "-1.751"), (_wien(4), "-0.908"), (_wien(5), "0.034"))) and _wien(0) == 0 and F(1, 2**11) <= F(5, 10000) < F(1, 2**10) and (w[4][2], w[4][3]) == (4.9375, 4.96875), says="(c) Ten. (d) Between 4.9375 and 4.96875 after five.")
    a("example 2, three glowing bodies", rounds_to(x_w, "4.9651") and rounds_to(b, "0.0028978") and rounds_to(b / 5772 * 1e9, "502") and rounds_to(b / 2700 * 1e9, "1073") and rounds_to(b / 310 * 1e6, "9.35") and rounds_to(math.log(5), "1.609"), says="(e) 502 nanometres, 1,073 nanometres, 9.35 micrometres. (f) Yes.")
    a("example 3", _brewery(4000) == -3000 and _brewery(6000) == 2000 and 1.5 * 5000 - 9000 == -1500 and _brewery(5000) == 500 and 9000 / 1.5 == 6000 and rounds_to(7000 / 1.5, "4666.7") and _brewery(4990) == -1515 and _brewery(5000) - _brewery(4990) == 2015 and close(_brewery(4999.9), -1500.15) and 1.5 * 10 == 15, says="**Answer:** No. The profit jumps from −1,500 to 500 at 5,000 litres and is never 0.")
    near = lambda f, x0, h=1e-6: (f(x0 - h), f(x0 + h))
    p1 = [near(lambda x: (x * x - 5 * x + 6) / (x - 2), 2), near(lambda x: abs(x - 2) / (x - 2), 2), near(lambda x: (1 - math.cos(x)) / (x * x), 0, 1e-3), near(lambda x: x * math.sin(1 / x), 0), near(lambda x: (math.sqrt(x) - 3) / (x - 9), 9)]
    a(1, all(close(v, -1, abs_=1e-5) for v in p1[0]) and p1[1] == (-1.0, 1.0) and all(close(v, 0.5, abs_=1e-6) for v in p1[2]) and all(abs(v) <= 1e-6 for v in p1[3]) and all(close(v, 1 / 6, abs_=1e-6) for v in p1[4]) and (math.floor(2.4999 + 0.5), math.floor(2.5 + 0.5)) == (2, 3) and math.exp(-1 / 1e-3) < 1e-300 and math.exp(1 / 1e-3 / 2) > 1e200, says="(a) hole, value −1. (b) jump of 2. (c) infinite. (d) hole, value $$\\tfrac12$$. (e) hole, value 0. (f) no rest. (g) jump of 1. (h) infinite, from the left only. (i) hole, value $$\\tfrac16$$.")
    fa, fb = 1, 3
    a(2, fa + 3 == 1 + fb and 9 + fb == 15 - 3 * fa and 3 * 2**2 == 12 and all(close((x**3 - 8) / (x - 2), 12, abs_=1e-4) for x in (2 - 1e-5, 2 + 1e-5)), says="(a) a = 1 and b = 3. (b) c = 12. (c) No c works.")
    a(3, (-2) ** 2 - (-2) - 6 == 0 and 3**2 - 3 - 6 == 0 and close(math.exp(math.log(2)) - 2, 0, abs_=1e-12) and math.floor(0.3**2) == math.floor((-0.3) ** 2) == 0 and math.floor(0.999**2) == 0 and math.floor(1.001**2) == 1 and close(math.cos(2 * (pi / 4)), 0, abs_=1e-12), says="(a) on $$[-3, 3]$$. (b) for x < −2 and for x > 2. (c) everywhere except −2 and 3. (d) everywhere except −2, a hole, and 3. (e) everywhere except $$\\tfrac{\\pi}{4} + k \\cdot \\tfrac{\\pi}{2}$$. (f) everywhere except ln 2. (g) everywhere except at $$\\pm\\sqrt{n}$$ for n = 1, 2, 3 and so on. (h) everywhere.")
    r4 = _halve(lambda x: x - math.exp(-x), 0.0, 1.0, 40)
    a(4, [r[0] for r in r4[:8]] == [0.5, 0.75, 0.625, 0.5625, 0.59375, 0.578125, 0.5703125, 0.56640625] and _all(((r4[0][1], "-0.107"), (r4[1][1], "0.278"), (r4[2][1], "0.090"), (r4[3][1], "-0.007"), (r4[4][1], "0.041"), (r4[5][1], "0.017"), (r4[6][1], "0.005"), (r4[7][1], "-0.001"))) and (round(r4[6][2], 2), round(r4[6][3], 2)) == (0.56, 0.57) and (round(r4[7][2], 2), round(r4[7][3], 2)) == (0.57, 0.57) and 2**19 == 524288 and 2**20 == 1048576 and rounds_to(r4[-1][0], "0.567143"), says="(a) $$f(x) = x - e^{-x}$$ is continuous and increasing, negative at 0 and positive at 1. (b) Eight halvings; 0.57. (c) 19.")
    a(5, close(2.1 * 20, 42) and 42 + 334 == 376 and close(2.1 * 19.2, 40.32) and rounds_to(376 + 4.19 * 0.2, "376.84") and rounds_to(376.84 - 40.32, "336.5") and close(376 + 4.19 * 19.5, 457.705) and close(376 + 4.19 * 20.5, 461.895) and close(4.19 * 1.0, 4.19) and 79 < 336.52 / 4.19 < 81, says="(a) $$Q = 2.1\\,(T + 20)$$ below 0 and $$Q = 376 + 4.19\\,T$$ above; a jump of 334 at 0. (b) $$T = \\tfrac{Q}{2.1} - 20$$, then 0, then $$\\tfrac{Q - 376}{4.19}$$; continuous. (c) Cannot be decided: between 42 and 376 kilojoules. (d) By 336.5 kilojoules in the first pot and by 4.19 in the second.")
    pay = lambda r: float(_loan_exact(r))
    a(6, _all(((pay(F(1, 100)), "316.01"), (pay(F(5, 1000)), "281.82"), (pay(F(25, 10000)), "265.61"), (pay(F(375, 100000)), "273.64"), (pay(F(4375, 1000000)), "277.71"), (pay(F(46875, 10**7)), "279.76"), (pay(F(484375, 10**8)), "280.79"))) and pay(F(46875, 10**7)) < 280 < pay(F(484375, 10**8)) and 12000 / 48 == 250, says="(a) 0 divided by 0 at r = 0; set A(0) = 250. (b) 280 lies between A(0) = 250 and A(0.01) = 316.01, and A is continuous. (c) Between 0.0046875 and 0.00484375. (d) Cancellation in the bottom of the fraction.")
    loan_rate = _halve(lambda r: pay(F(r)) - 280, 0.001, 0.01, 40)[-1][0]
    a("6, the rate", rounds_to(loan_rate * 100, "0.4724") and rounds_to(loan_rate * 1200, "5.67") and close(pay(F(1, 10**6)), 250 + 6125e-6, abs_=1e-4), says="0.4724% a month")
    g7 = lambda x: math.exp(x) - 3 * x
    z7 = (_halve(g7, 0.0, 1.0, 50)[-1][0], _halve(g7, 1.0, 2.0, 50)[-1][0])
    a(7, rounds_to(z7[0], "0.619") and rounds_to(z7[1], "1.512") and g7(0) > 0 and g7(2) > 0 and g7(1) < 0 and all(x * x + 1 > 0 for x in (0, 1, 2)) and math.floor(3 - 1 / 1000) == 2, says='(a) Equal signs do not rule out zeros; there are two. (b) g has an infinite break at $$\\sqrt2$$, and no zero. (c) "At least one", and no position. (d) The limit is 2, because the whole-number part jumps at 3.')
    e, m = 0.967, 0.05
    f8 = lambda x: x - e * math.sin(x) - m
    need = lambda width, tol: next(n for n in range(1, 100) if width / 2 ** (n + 1) < tol)

    def rule_steps(mm, tol=1e-6):
        true = _halve(lambda x: x - e * math.sin(x) - mm, mm, mm + e, 60)[-1][0]
        x, n = mm, 0
        while abs(x - true) >= tol:
            x, n = mm + e * math.sin(x), n + 1
        return n, true

    s8 = [rule_steps(mm) for mm in (0.01, 0.05, 1.0)]
    a(8, rounds_to(m - e * 0.04998 - m, "-0.0483") and rounds_to(1.017 - e * 0.8505 - m, "0.1446") and f8(m) < 0 < f8(m + e) and need(e, 1e-6) == 19 and [s[0] for s in s8] == [207, 68, 12] and _all(((s8[0][1], "0.2377"), (s8[1][1], "0.5797"), (s8[2][1], "1.9114"), (e * math.cos(0.2377), "0.940"), (e * math.cos(0.5797), "0.809"), (e * math.cos(1.9114), "-0.323"))), says="(a) f(0.05) = −0.0483 and f(1.017) = 0.1446, and f is continuous. (b) 19. (c) 19, 19 and 19. (d) 0.940, 0.809 and −0.323 against 0.5; bisection, or a fast method that falls back on bisection.")
    wind = (350, 355, 5, 10, 20)
    north = sum((0.9848, 0.9962, 0.9962, 0.9848, 0.9397)) / 5
    east = sum((-0.1736, -0.0872, 0.0872, 0.1736, 0.3420)) / 5
    arrow = lambda angles: (sum(math.cos(math.radians(t)) for t in angles) / len(angles), sum(math.sin(math.radians(t)) for t in angles) / len(angles))
    direction = lambda angles: math.degrees(math.atan2(arrow(angles)[1], arrow(angles)[0])) % 360
    a(9, sum(wind) / 5 == 148 and sum((-10, -5, 5, 10, 20)) / 5 == 4 and rounds_to(math.degrees(math.atan2(east, north)), "4.0") and rounds_to(direction(wind), "4.0") and rounds_to(direction((0, 179)), "89.5") and rounds_to(direction((0, 181)), "270.5") and rounds_to(math.hypot(*arrow((0, 179))), "0.0087"), says="(a) 148°; the wind is from the north. (b) The number for a direction jumps by 360 at north. (c) 4°. (d) 4.0°. (e) 89.5° and 270.5°: opposite winds have no mean direction, and the short mean arrow shows it.")
    a(10, 600 - 1900 == -1300, says="(a) $$g = u - d$$ is continuous, −1,300 at 8:00 and at least 0 at 14:00. (b) Cannot be decided. (c) Yes. (d) The argument fails, and the time exists all the same: from 16:00 to 17:00 she was in the hut on both days.")
    cosfix = _halve(lambda x: math.cos(x) - x, 0.0, 1.0, 50)[-1][0]
    lake = lambda x: 3.2 * x * (1 - x)
    a(11, 0 <= math.cos(1) <= math.cos(0) <= 1 and rounds_to(cosfix, "0.7391") and close(1 - 0.5, 0.5) and close(lake(1 - 1 / 3.2), 1 - 1 / 3.2) and abs(-3.2 * (1 - 2 * (1 - 1 / 3.2))) > 1, says="(a) $$g(x) = f(x) - x$$ is at least 0 at 0 and at most 0 at 1. (b) The cosine maps $$[0, 1]$$ into itself. (c) For example a step from 1 to 0, $$\\tfrac{x + 1}{2}$$ without the end 1, and x + 1. (d) No: 1 − x and the lake both have fixed points that the rule does not reach.")
    a(12, all(abs(x * 1) <= abs(x) for x in (0.1, -0.01)) and close(math.sin(1 / (1 / (pi / 2 + 2 * pi * 50))), 1) and close(math.sin(1 / (1 / (3 * pi / 2 + 2 * pi * 50))), -1), says='(a) Every period of $$\\sin\\tfrac1x$$ near 0 gives all values from −1 to 1. s has a break at 0, so "skips no value" does not imply "continuous". (b) $$\\lvert t(x) \\rvert \\le \\lvert x \\rvert$$ gives continuity at 0. Elsewhere the values near a and the values 0 are mixed in every window.')
    race = lambda t: 14.065 * t + 1.5 * (math.sin(pi * t / 2) ** 2 - t / 3)
    a(13, close(42.195 / 3, 14.065) and close(race(0), 0, abs_=1e-12) and close(race(3), 42.195) and all(rounds_to(race(t + 2) - race(t), "27.13") for t in (0, 0.25, 0.5, 0.77, 1)) and close(2 * 14.065, 28.13) and all(race(t + 0.01) > race(t) for t in (0, 0.5, 1, 1.5, 2, 2.5, 2.99)), says="(a) $$g(t) = d(t + 1) - d(t) - 14.065$$ has $$g(0) + g(1) + g(2) = 0$$. (b) No: in the given race every stretch of two hours covers 27.13 kilometres. (c) One hour fits into three hours a whole number of times, and two hours do not.")
    a("13, a possible race", 1.5 * pi < 4.713 and close(14.065 - 4.713 - 0.5, 8.852) and _all(((race(1) - race(0), "15.065"), (race(2) - race(1), "12.065"), (race(3) - race(2), "15.065"))), says="$$d(v) - d(u) \\ge (14.065 - 4.713 - 0.5)(v - u) = 8.852\\,(v - u)$$")
    ln2 = math.log(2)
    a("paper, by hand", rounds_to(ln2, "0.693") and rounds_to(2 * ln2, "1.386"), says="2 ln 2 = 1.386")
    a("paper, work it", _all(((math.log(1 / 0.95), "0.05129"), (0.9 * math.log(0.9 / 0.95), "-0.04866"), (0.1 * ln2, "0.06931"), (0.9 * math.log(0.9 / 0.95) + 0.1 * ln2, "0.02065"), (_js_mix(0.1), "0.036"), (math.log(1 / 0.75), "0.28768"), (0.5 * math.log(0.5 / 0.75), "-0.20273"), (0.5 * ln2, "0.34657"), (0.5 * math.log(0.5 / 0.75) + 0.5 * ln2, "0.14384"), (_js_mix(0.5), "0.216"), (0.001 * math.log(0.001), "-0.0069"))) and _js_mix(1e-9) < 1e-8 and close(_js_mix(1 - 1e-12), ln2, abs_=1e-9), says="**Answer:** (a) W = t and δ = t. (b) 0.036 and 0.216.")


# ----- 8.8 the exact definition -----


def _reading(t):
    """The balance of the opening: grams, t seconds after the weight comes down."""
    return 200 + 30 * math.exp(-2 * t) * math.cos(15 * t)


def _supply_volts(t):
    """The power supply of example 3: volts, t milliseconds after switching on."""
    return 5 + 1.2 * math.exp(-t / 2) + 0.02 * math.sin(40 * t)


def _first_index(test, start=1):
    n = start
    while not test(n):
        n += 1
    return n


def _square_units(k):
    """Places and heights of the k steps for the square on [0, 1]."""
    return [((j - 0.5) / k, F(2 * j - 1, k * k)) for j in range(1, k + 1)]


def _stair_error(f, steps, points=4001):
    """Largest distance on a grid between f and the staircase with these (place, height) steps."""
    worst = 0.0
    for i in range(points):
        x = i / (points - 1)
        s = sum(float(h) for m, h in steps if x >= m)
        worst = max(worst, abs(s - f(x)))
    return worst


def _sigma(t):
    """The logistic function, written so that a large negative t does not overflow."""
    if t >= 0:
        return 1 / (1 + math.exp(-t))
    return math.exp(t) / (1 + math.exp(t))


def _smooth_error(k, w, points=4001):
    units = _square_units(k)
    worst = 0.0
    for i in range(points):
        x = i / (points - 1)
        g = sum(float(h) * _sigma(w * (x - m)) for m, h in units)
        worst = max(worst, abs(g - x * x))
    return worst


@page(S + "the-exact-definition/")
def _(a):
    k_beep = _first_index(lambda k: abs(_reading(k * 0.02) - _reading((k - 1) * 0.02)) < 0.01)
    a("opening, the beep", k_beep == 21 and rounds_to(_reading(0.40), "212.943") and rounds_to(_reading(0.42), "212.949") and rounds_to(_reading(0.42), "212.95") and 0.06 < (_reading(0.42) - 200) / 200 < 0.07, says="The reading was 212.943 at 0.40 seconds and 212.949 at 0.42 seconds")
    extremes = [t / 1000 for t in range(1, 600) if (_reading((t - 1) / 1000) - _reading(t / 1000)) * (_reading(t / 1000) - _reading((t + 1) / 1000)) < 0]
    a("opening, the first swings", rounds_to(extremes[0], "0.20") and rounds_to(extremes[1], "0.41") and rounds_to(_reading(extremes[0]), "180.09") and rounds_to(_reading(extremes[1]), "213.10"), says="climb from 180.09 to 213.10")
    settle = lambda eps: math.log(30 / eps) / 2
    late = [settle(eps) + 0.001 * i for eps in (1, 0.1, 0.01) for i in range(1, 3000)]
    a("opening, settling times", _all(((settle(1), "1.70"), (settle(0.1), "2.85"), (settle(0.01), "4.00"), (settle(0.001), "5.15"), (math.log(3000) / 2, "4.003"), (math.log(10) / 2, "1.15"))) and all(abs(_reading(t) - 200) < 30 * math.exp(-2 * t) + 1e-12 for t in late) and all(abs(_reading(settle(0.01) + 0.001 * i) - 200) < 0.01 for i in range(1, 3000)), says="| from this time on | 1.70 s | 2.85 s | 4.00 s | 5.15 s |")
    a("step 1", rounds_to(15 / math.pi, "4.8") and [round((2 if n % 2 else 1) / n, 2) for n in range(1, 7)] == [2.0, 0.5, 0.67, 0.25, 0.4, 0.17], says="2, 0.5, 0.67, 0.25, 0.4, 0.17")
    seq = lambda n: F(3 * n + 1, n + 2)
    a("step 2, the table", all(abs(seq(n) - 3) == F(5, n + 2) for n in (1, 7, 100)) and [_first_index(lambda n, e=e: abs(seq(n) - 3) < e) for e in (F(1, 10), F(1, 100), F(1, 1000))] == [49, 499, 4999] and seq(48) == F(29, 10) and seq(49) == F(148, 51) and rounds_to(float(seq(49)), "2.902"), says="| you answer N | 49 | 499 | 4,999 |")
    a("step 2, the figure", _first_index(lambda n: abs(seq(n) - 3) < F(3, 4)) == 5 and _first_index(lambda n: abs(seq(n) - 3) < F(35, 100)) == 13, says="entered for good at the index 5, the narrower one at the index 13")
    lo, hi = math.sqrt(8.5), math.sqrt(9.5)
    a("step 4, one tolerance", rounds_to(lo, "2.9155") and rounds_to(hi, "3.0822") and rounds_to(3 - lo, "0.0845") and rounds_to(hi - 3, "0.0822") and rounds_to(0.5 / 7, "0.0714") and 0.5 / 7 < hi - 3, says="$$\\delta = 0.0822 \\quad\\text{answers}\\quad \\varepsilon = 0.5$$")
    worst = lambda d, a0, steps=2000: max(abs((a0 + d * (2 * i / steps - 1)) ** 2 - a0 * a0) for i in range(1, steps))
    a("step 4, the promise", rounds_to(10 / 7, "1.43") and rounds_to(4.42**2, "19.54") and rounds_to(4.42**2 - 9, "10.54") and all(worst(min(1, e / 7), 3) < e for e in (0.001, 0.5, 3, 10, 100)) and worst(10 / 7, 3) > 10, says="$$4.42^2 = 19.54$$ is 10.54 away from 9")
    a("step 6", rounds_to(1 / math.sqrt(1e6), "0.001") and all(abs(_reading(settle(e) * 1.0001) - 200) < e for e in (5, 0.3, 1e-4)), says="so $$\\delta = \\tfrac{1}{\\sqrt{B}} = 0.001$$ wins")
    a("step 7", [2 * p + 1 for p in (3, 100, 10000)] == [7, 201, 20001] and all(worst(min(1, 0.3 / (2 * p + 1)), p) < 0.3 for p in (3, 100, 10000)) and [_first_index(lambda n, x=x: x**n < 0.01) for x in (0.9, 0.99, 0.999)] == [44, 459, 4603] and all((p + 0.05) ** 2 - p * p > 1 for p in (10.1, 50)), says="| first index N with $$x^N < 0.01$$ | 44 | 459 | 4,603 |")
    a("where it comes from", rounds_to(0.01 / (2 * 5), "0.001") and rounds_to(0.01 / (2 * 4), "0.00125") and rounds_to(3.001 * 4.00125, "12.0078") and abs(3.001 * 4.00125 - 12) < 0.01, says="$$3.001 \\cdot 4.00125 = 12.0078$$")
    speed = lambda t: 7200 / t
    a("example 1", _all(((7200 / 101, "71.2871"), (7200 / 99, "72.7273"), (72 - 7200 / 101, "0.7129"), (7200 / 99 - 72, "0.7273"), (7200 / 100.1, "71.9281"), (7200 / 99.9, "72.0721"), (72 - 7200 / 100.1, "0.0719"), (7200 / 99.9 - 72, "0.0721"), (720 / 101, "7.1287"), (7.2 - 720 / 101, "0.0713"), (speed(72.71), "99.02"), (speed(71.29), "101.00"))) and F(71, 100) * F(100, 71) == 1 and all(abs(speed(72 + s * min(1, 0.71 * e) * 0.9999) - 100) < e for e in (0.01, 1, 5, 50) for s in (-1, 1)), says="**Answer:** (a) 0.71 seconds, and 0.0719 seconds. (b) $$\\delta = \\min(1, 0.71\\,\\varepsilon)$$. (c) The allowed timing error shrinks to 0.071 seconds.")
    err = lambda n: 12 / n + 3 / math.sqrt(n)
    a("example 2", _first_index(lambda n: n > 48 and n > 144) == 145 and _first_index(lambda n: n > 480 and n > 14400) == 14401 and _first_index(lambda n: err(n) < 0.5) == 77 and _first_index(lambda n: err(n) < 0.05) == 4066 and _all(((12 / 77, "0.156"), (3 / math.sqrt(77), "0.342"), (err(77), "0.498"), (err(76), "0.502"))) and (24 / 0.5, 36 / 0.25) == (48, 144) and close(24 / 0.05, 480) and close(36 / 0.05**2, 14400) and 145 == 2 * 60 + 25 and rounds_to(14401 / 3600, "4.0") and 4066 // 60 == 67 and all(err(n) < e for e, n in ((0.5, 145), (0.05, 14401), (0.003, int(36 / 0.003**2) + 1))), says="**Answer:** (a) 145 fixes. (b) 14,401 fixes.")
    when = lambda e: 2 * math.log(1.2 / (e - 0.02))
    a("example 3", _all(((when(0.5), "1.83"), (when(0.1), "5.42"), (when(0.05), "7.38"), (when(0.03), "9.57"), (when(0.025), "10.96"), (2 * math.pi / 40, "0.157"), (2 * math.log(1200), "14.2"))) and all(abs(_supply_volts(when(0.05) + 0.01 * i) - 5) < 0.05 for i in range(1, 2000)) and all(_supply_volts((math.pi / 2 + 2 * math.pi * j) / 40) - 5 > 0.02 for j in range(0, 400, 7)) and all(_supply_volts((3 * math.pi / 2 + 2 * math.pi * j) / 40) < 4.981 for j in range(91, 400, 7)), says="| within ε from this time on | 7.38 ms | 9.57 ms | 10.96 ms | never |")
    p1 = lambda n: F(4 * n - 1, 2 * n + 3)
    a(1, _first_index(lambda n: abs(p1(n) - 2) < F(1, 100)) == 349 and all(abs(p1(n) - 2) == F(7, 2 * n + 3) for n in (1, 9)) and _first_index(lambda n: n > 350) == 351 and _first_index(lambda n: 1 / math.sqrt(n) < 0.01, 9990) == 10001 and _first_index(lambda n: 0.9**n < 0.01) == 44 and _first_index(lambda n: F(1, n * n) < F(1, 100)) == 11 and _all(((float(p1(349)), "1.99001"), (float(p1(348)), "1.98999"), (0.9**44, "0.0097"), (0.9**43, "0.0108"), (1 / 121, "0.0083"), (math.log(0.01), "-4.6052"), (math.log(0.9), "-0.10536"), (math.log(0.01) / math.log(0.9), "43.7"))) and p1(349) == F(1395, 701) and p1(348) == F(1391, 699), says="(a) N = 349; any whole N above $$\\tfrac12\\left(\\tfrac7\\varepsilon - 3\\right)$$. (b) N = 10,001; above $$\\tfrac{1}{\\varepsilon^2}$$. (c) N = 44; above $$\\tfrac{\\ln \\varepsilon}{\\ln 0.9}$$. (d) N = 11; above $$\\tfrac{1}{\\sqrt\\varepsilon}$$.")
    a(2, close(0.1 / 4, 0.025) and close(0.1 / 2, 0.05) and close(1.9**2, 3.61) and close(2.1**2, 4.41) and rounds_to(4 - 3.61, "0.39") and rounds_to(4.41 - 4, "0.41") and _all(((1 / 2.1, "0.47619"), (1 / 1.9, "0.52632"), (0.5 - 1 / 2.1, "0.02381"), (1 / 1.9 - 0.5, "0.02632"))) and min(4, 2 * 0.1) < 0.39 and close(0.1 / 8, 0.0125) and all(abs(math.sqrt(4 + s * min(4, 2 * e) * 0.999) - 2) < e for e in (0.01, 0.1, 1, 5) for s in (-1, 1)) and all(abs(1 / (0.5 + s * min(0.25, e / 8) * 0.999) - 2) < e for e in (0.01, 0.1, 1, 5) for s in (-1, 1)), says="(a) 0.025; $$\\tfrac\\varepsilon4$$. (b) 0.05; $$\\tfrac\\varepsilon2$$. (c) 0.39; for example $$\\min(4, 2\\varepsilon)$$. (d) 0.0238; for example $$\\min\\!\\left(0.25, \\tfrac\\varepsilon8\\right)$$.")
    a(3, True, says="As in the solution. (e) The limit of f at −∞ is 3. (f) f goes to −∞ at a from the right.")
    in_a = lambda seq, eps, n0: all(abs(seq(n)) < eps for n in range(n0, n0 + 400))
    alt = lambda n: 1 if n % 2 else 0
    drop = lambda n: max(0, 4 - n)
    odd = lambda n: 0 if n % 2 else n // 2
    a(4, in_a(lambda n: 1 / n, 0.01, 101) and not in_a(alt, 0.5, 1000) and any(alt(n) == 0 for n in (1000, 1001)) and in_a(alt, 2, 1) and in_a(drop, 1e-9, 4) and [drop(n) for n in range(1, 7)] == [3, 2, 1, 0, 0, 0] and [odd(n) for n in range(1, 9)] == [0, 1, 0, 2, 0, 3, 0, 4] and not in_a(lambda n: 1, 0.5, 1) and in_a(lambda n: 1, 2, 1), says="(a) A: the limit is 0. B: the terms are 0 from some index on. C: the terms come as close to 0 as you like again and again. D: the sequence is bounded. (b) As in the table. (c) B gives A, and A gives C and D. For example 0, 1, 0, 2, 0, 3 and so on.")
    tau = 2.0
    a(5, 2**12 == 4096 and 2**13 == 8192 and _all(((13 * math.log(2), "9.01"), (13 * math.log(2) * tau, "18.0"), (13 * math.log(2) * tau, "18.02"), (17 * math.log(2), "11.78"), (17 * math.log(2) * tau, "23.6"), (17 * math.log(2) * tau, "23.57"), (math.log(2), "0.693"), (math.log(2) * tau, "1.39"), (math.exp(-9.01), "0.000122"), (1 / 8192, "0.000122"), (4 * 1.39, "5.56"), (23.57 - 18.02, "5.55"))) and 55450 < 1e6 / 18.02 < 55550 and 55450 < 1e6 / (13 * math.log(2) * tau) < 55550 and 42350 < 1e6 / (17 * math.log(2) * tau) < 42450, says="(a) 18.0 microseconds. (b) About 55,500. (c) 23.6 microseconds and about 42,400. (d) $$(b + 1) \\ln 2 \\cdot \\tau$$; each bit costs 0.693 τ. (e) It never reaches $$V_0$$, and it has the limit $$V_0$$, with $$M = \\tau \\ln\\tfrac{V_0}{\\varepsilon}$$.")
    power = lambda v: 2000 * (v / 12) ** 3
    c_lo, c_hi = 1684.8 ** (1 / 3), 1771.2 ** (1 / 3)
    s_lo, s_hi = 172.8 ** (1 / 3), 259.2 ** (1 / 3)
    a(6, close(1950 * 1728 / 2000, 1684.8) and close(2050 * 1728 / 2000, 1771.2) and _all(((c_lo, "11.8992"), (c_hi, "12.0992"), (12 - c_lo, "0.1008"), (c_hi - 12, "0.0992"), (50 / 2000 * 100, "2.5"), (0.0992 / 12 * 100, "0.83"), (50 / 543, "0.092"), (s_lo, "5.570"), (s_hi, "6.376"), (6 - s_lo, "0.430"), (s_hi - 6, "0.376"), (power(12.0992), "2050.0"), (power(6.376), "300.0"))) and 12**3 == 1728 and 169 + 156 + 144 == 469 and 2000 * 469 / 1728 < 543 and power(6) == 250 and close(200 * 1728 / 2000, 172.8) and close(300 * 1728 / 2000, 259.2) and all(abs(power(12 + s * min(1, e / 543) * 0.9999) - 2000) < e for e in (0.5, 50, 400, 5000) for s in (-1, 1)) and all((v - 12) * (v * v + 12 * v + 144) == v**3 - 1728 for v in (5, 11, 13)), says="(a) Within 0.099 metres a second. (b) 2.5% of the power against 0.83% of the speed. (c) $$\\delta = \\min\\!\\left(1, \\tfrac{\\varepsilon}{543}\\right)$$, which gives 0.092 for ε = 50. (d) Within 0.376 metres a second, because the curve is flatter there.")
    q = lambda x: x * x + x - 2
    a(7, close(q(1.49), 1.7101) and close(1.49**2, 2.2201) and q(1.49) > 1 and close(q(1.25), 0.8125) and all(abs(q(1 + s * min(1, e / 4) * 0.9999)) < e for e in (0.01, 1, 3, 40) for s in (-1, 1)) and all(abs((2 + s * min(1, e / 5) * 0.9999) ** 2 - 4) < e for e in (0.01, 1, 4, 40) for s in (-1, 1)) and all(1 / n < e for e, n in ((0.3, 4), (0.01, 101))), says="(a) δ may not depend on x; $$\\min\\!\\left(1, \\tfrac\\varepsilon5\\right)$$ works. (b) ε was chosen and not given, and N came first; N above $$\\tfrac1\\varepsilon$$ works. (c) The place itself is excluded; the limit is 0, and the function is not continuous at 0. (d) The argument runs from the goal backwards and bounds the wrong way; $$\\min\\!\\left(1, \\tfrac\\varepsilon4\\right)$$ works.")
    a(8, _all(((3 / 4, "0.75"), (3 / 25, "0.12"), (3 / 81, "0.037"), (math.sqrt(30), "5.5"), (math.sqrt(300), "17.3"))) and all(3 / (math.sqrt(3 / e) * 1.001) ** 2 < e for e in (1, 0.01, 1e-6)) and 0.002 > 0.001 and 0.01 > 0.002, says="(a) Cannot be decided. (b) Cannot be decided. (c) True, with $$M = \\sqrt{\\tfrac3\\varepsilon}$$. (d) False, by ε = 0.001. (e) Yes: the bound and the report are both ceilings, and two ceilings can both hold.")
    a(9, rounds_to(math.ulp(1.0) * 1e16, "2.2") and rounds_to(math.ulp(1e9) * 1e7, "1.2") and math.ulp(1e9) > 100 * 1e-9 and abs(1e-12 - 5e-12) < 1e-9 and close(1e-9 * 1e9, 1) and not (abs(1e-12 - 5e-12) <= 1e-9 * 5e-12) and rounds_to(1.2e-7 / 1e-9, "120") and 8.0e6 < 1 / 1.2e-7 < 8.5e6 and not (abs(3.0 - 0.0) <= 1e-9 * 3.0), says='(a) A test for exact equality. (b) "Equal", which is not sensible. (c) Agreement in nine digits in (a), "not equal" in (b). (d) "Not equal" for every a except 0. (e) It is one ε, and it must fit the scale of the numbers.')
    volt = lambda d: 27 / d
    rows = {10: ("9.963", "10.037", "0.037"), 20: ("19.853", "20.149", "0.149"), 40: ("39.416", "40.602", "0.602"), 80: ("77.698", "82.443", "2.443")}
    room = lambda d: 27 / d - 27 / (d + 0.5)
    a(10, all(rounds_to(27 / (volt(d) + 0.01), lo_) and rounds_to(27 / (volt(d) - 0.01), hi_) and rounds_to(max(d - 27 / (volt(d) + 0.01), 27 / (volt(d) - 0.01) - d), e_) for d, (lo_, hi_, e_) in rows.items()) and (volt(10), volt(20), volt(40), volt(80)) == (2.7, 1.35, 0.675, 0.3375) and _all(((room(10), "0.129"), (room(20), "0.033"), (room(40), "0.0083"), (room(80), "0.0021"), (2.443 / 0.037, "66"), (27 / 0.3354, "80.50"))) and all(close(room(d), 13.5 / (d * (d + 0.5))) and room(d) < 27 / (d - 0.5) - 27 / d for d in (10, 33, 80)) and 4.5 < 0.01 / 0.0021 < 5 and all(room(d1) > room(d2) for d1, d2 in ((10, 11), (40, 80), (79, 80))), says="(a) 0.037, 0.149, 0.602 and 2.443 centimetres. (b) 0.129, 0.033, 0.0083 and 0.0021 volts. (c) Yes, 0.002 volts: the function is uniformly continuous on that range. (d) No.")
    a(11, all(abs(x * math.sin(1 / x)) <= abs(x) for x in (0.3, -0.01, 1e-5)) and 9 + 6 + 4 == 19 and rounds_to(1 / 19, "0.0526") and rounds_to(2.0526**3, "8.648") and all(abs((2 + s * min(1, e / 19) * 0.9999) ** 3 - 8) < e for e in (0.01, 1, 10, 100) for s in (-1, 1)) and all(abs(math.sqrt(p + s * min(p, e * math.sqrt(p)) * 0.9999) - math.sqrt(p)) < e for p in (0.01, 4, 900) for e in (0.001, 0.1, 5) for s in (-1, 1)) and all((x - 2) * (x * x + 2 * x + 4) == x**3 - 8 for x in (1, 3, 7)), says="(a) δ = ε. (b) $$\\delta = \\min\\!\\left(1, \\tfrac{\\varepsilon}{19}\\right)$$. (c) $$\\delta = \\min(a, \\varepsilon \\sqrt a)$$.")
    a(12, _first_index(lambda n: 10 / n < 1) == 11 and max([10 / n for n in range(1, 11)] + [1]) == 10 and close(16 / 2 * 0.01, 0.08) and rounds_to(1 / 3.92, "0.2551") and abs(1 / 3.92 - 0.25) < 0.01 and abs(1 / 4.08 - 0.25) < 0.01, says="(a) Use ε = 1 and the largest of the finitely many early terms. (b) Use $$\\varepsilon = \\tfrac{L}{2}$$. (c) Ask for $$\\lvert a_n - L \\rvert < \\tfrac{L^2}{2}\\,\\varepsilon$$ beyond the index from (b).")
    frac = lambda x: 1 / x - math.floor(1 / x)
    a(13, all(close(frac(1 / (n + 0.5)), 0.5) for n in range(1, 40)) and close(frac(0.4), 0.5) and rounds_to(1 / 1.5, "0.667"), says="(a) Use the δ of f as the tolerance for the sequence. (b) The points handed back for $$\\delta = \\tfrac1n$$ form the sequence. (c) $$x_n = \\tfrac{1}{n + 0.5}$$ gives $$h(x_n) = 0.5$$, which does not go to h(0) = 0.")
    square = lambda x: x * x
    a("paper, the staircase", [float(h) for _, h in _square_units(10)][:3] == [0.01, 0.03, 0.05] and float(_square_units(10)[-1][1]) == 0.19 and sum(h for _, h in _square_units(10)) == 1 and rounds_to(_stair_error(square, _square_units(10)), "0.0975") and close(1 - 0.95**2, 0.0975) and close(0.95**2, 0.9025) and close(_stair_error(square, _square_units(100)), 0.009975) and F(4 * 100 - 1, 4 * 100**2) < F(1, 100) < F(4 * 99 - 1, 4 * 99**2) and 100**10 == 10**20, says="the staircase is at 1 and the curve at 0.9025, a distance of 0.0975")
    a("paper, the smooth sum", _all(((_smooth_error(10, 10), "0.120"), (_smooth_error(10, 40), "0.023"), (_smooth_error(10, 200), "0.060"), (_smooth_error(10, 1000), "0.087"), (_smooth_error(10, 10000), "0.096"))) and 4 < 0.0975 / _smooth_error(10, 40) < 4.5 and _smooth_error(24, 96) < 0.01 < _smooth_error(23, 92), says="| largest distance from x² | 0.120 | 0.023 | 0.060 | 0.087 | 0.096 |")
    root_equal = lambda k: [((j - 0.5) / k, math.sqrt(j / k) - math.sqrt((j - 1) / k)) for j in range(1, k + 1)]
    root_rise = lambda k: [(((2 * j - 1) / (2 * k)) ** 2, 1 / k) for j in range(1, k + 1)]
    a("paper, work it", _stair_error(math.sqrt, root_equal(50)) < 0.1 < _stair_error(math.sqrt, root_equal(49), 20001) and rounds_to(1 / 12, "0.083") and _stair_error(math.sqrt, root_rise(6)) < 0.0834 and close(1 / (2 * 5), 0.1) and math.sqrt(1 / 100) == 0.1, says="**Answer:** (a) 50 pieces. (b) The error is at most $$\\tfrac{1}{2k}$$, and 6 steps win.")


# ----- 8.9 what the real numbers guarantee -----


def _route(r):
    """Length in km of the tight route between two places 5 km from the centre, around a circle of radius r km."""
    return 2 * math.sqrt(25 - r * r) + r * (math.pi - 2 * math.acos(r / 5))


def _dedekind(x, d=2):
    """Dedekind's step towards the square root of d."""
    return x * (x * x + 3 * d) / (3 * x * x + d)


def _cable(a):
    """Yearly cost of the cable of example 1 with the cross-section a."""
    return 40 * a + 250000 / a


def _train_marks(marks, decay=0.0):
    """Weights of the one-weight classifier after the numbers of steps in marks."""
    w, out = 0.0, {}
    for n in range(1, max(marks) + 1):
        w += 1 / (1 + math.exp(w)) - decay * w
        if n in marks:
            out[n] = w
    return out


def _train_stop(tol):
    """Step and weight at which the loss first changes by less than tol."""
    loss = lambda w: math.log1p(math.exp(-w))
    w, n = 0.0, 0
    prev = loss(w)
    while True:
        n += 1
        w += 1 / (1 + math.exp(w))
        now = loss(w)
        if prev - now < tol:
            return n, w
        prev = now


def _chords(n):
    """Total length of n chords under the parabola y = x^2 between 0 and 1."""
    return sum(math.hypot(1 / n, ((k + 1) / n) ** 2 - (k / n) ** 2) for k in range(n))


@page(S + "what-the-real-numbers-guarantee/")
def _(a):
    turn = math.acos(3 / 5)
    a("opening, the tight route", math.sqrt(25 - 9) == 4 and _all(((turn, "0.9273"), (math.pi - 2 * 0.9273, "1.2870"), (3 * 1.2870, "3.861"), (_route(3), "11.861"))), says="$$4 + 3.861 + 4 = 11.861 \\text{ km}$$")
    more = lambda d: (_route(3 + d) - _route(3)) * 1000
    a("opening, the clearances", _all(((more(0.1), "131.2"), (more(0.01), "12.9"), (more(0.001), "1.29"), (more(1e-6) * 1000, "1.3"))) and all(more(d) > 0 for d in (1e-9, 1e-7, 1e-5)) and more(1e-7) < more(1e-6), says="| longer than 11.861 km by | 131.2 m | 12.9 m | 1.29 m | 1.3 mm |")
    a("opening, the price of a metre", rounds_to(math.pi - 2 * turn, "1.29") and round(1.29 * 1800, -2) == 2300, says="which is 2,300 in money")
    a("step 1, the test", F(100, 101) > 1 - F(1, 100) and rounds_to(100 / 101, "0.9901") and not F(99, 100) > 1 - F(1, 100), says="$$\\tfrac{100}{101} = 0.9901$$")
    a("step 1, tops need not occur together", rounds_to(math.sqrt(2), "1.414") and all(close(math.sin(t) + math.cos(t), math.sqrt(2) * math.sin(t + math.pi / 4)) for t in (0.0, 0.3, 1.0, 2.5, 4.0)), says="and its supremum is $$\\sqrt2 = 1.414$$, not 2")
    low = [F(1), _dedekind(F(1)), _dedekind(_dedekind(F(1)))]
    high = [F(3, 2), _dedekind(F(3, 2)), _dedekind(_dedekind(F(3, 2)))]
    a("step 2, the table", low[1:] == [F(7, 5), F(1393, 985)] and high[1:] == [F(99, 70), F(3880899, 2744210)] and all(x * x < 2 for x in low) and all(x * x > 2 for x in high) and low[0] < low[1] < low[2] < high[2] < high[1] < high[0] and _all(((low[2], "1.4142132"), (high[1], "1.4142857"), (high[2], "1.4142135624"))), says="| ceiling $$\\tfrac32$$ | $$\\tfrac{99}{70} = 1.4142857$$ | $$\\tfrac{3880899}{2744210} = 1.4142135624$$ |")
    tries = [(F(p, q), d) for p in (1, 2, 7, 10) for q in (1, 3, 5) for d in (2, 3, 7)]
    a("step 2, the two identities", all(_dedekind(x, d) - x == 2 * x * (d - x * x) / (3 * x * x + d) and _dedekind(x, d) ** 2 - d == (x * x - d) ** 3 / (3 * x * x + d) ** 2 for x, d in tries), says="$$y - x = \\frac{2x\\,(2 - x^2)}{3x^2 + 2} \\qquad\\qquad y^2 - 2 = \\frac{(x^2 - 2)^3}{(3x^2 + 2)^2}$$")
    a("step 4, sines", _all(((math.sin(22), "-0.00885"), (math.sin(355), "-0.00003"), (math.sin(8), "0.989"), (math.sin(33), "0.99991"), (math.sin(366), "0.99999"))), says="sin 22 = −0.00885 and sin 355 = −0.00003")
    harmonic = lambda n: sum(F(1, k) for k in range(1, n + 1))
    a("step 5, the trap of the neighbours", rounds_to(math.sqrt(1000001) - math.sqrt(1000000), "0.0005") and close(math.sqrt(1000001) - math.sqrt(1000000), 1 / (math.sqrt(1000001) + math.sqrt(1000000)), rel=1e-6) and all(harmonic(2 * n) - harmonic(n) >= F(1, 2) for n in (1, 2, 5, 40, 150)), says="At n = 1,000,000 that is 0.0005")
    a("step 5, the table", [q / (1 - q) for q in (F(1, 2), F(9, 10), F(99, 100), F(999, 1000))] == [1, 9, 99, 999], says="| the rest of the way is at most this times the last step | 1 | 9 | 99 | 999 |")
    a("step 6, at least 50 metres", rounds_to(more(0.05), "65") and all(more(0.05) < more(d) for d in (0.0501, 0.06, 0.5, 1.0, 2.0)) and close(_route(5), 5 * math.pi), says="it is 65 m longer than 11.861 km")
    a("step 7, one over x", all(F(1, n) - F(1, 2 * n) == F(1, 2 * n) and 2 * n - n == n for n in (1, 10, 1000)), says="their values n and 2n move apart")
    best = math.sqrt(6250)
    a("example 1, the box and the best size", _cable(100) == 6500 and 250000 / 38 > 6500 and 40 * 163 > 6500 and 38 < best < 163 and _all(((best, "79.06"), (_cable(best), "6324.56"), (40 * 79.06, "3162.40"), (250000 / 79.06, "3162.16"))), says="The cheapest cross-section is 79.06 mm², at 6,324.56 a year.")
    sold = (35, 50, 70, 95, 120, 150)
    a("example 1, the sizes that are sold", _all(((_cable(70), "6371.43"), (_cable(95), "6431.58"), (_cable(120), "6883.33"), (2800 + 3571.43, "6371.43"), (3800 + 2631.58, "6431.58"), (6371.43 - 6324.56, "46.87"), (46.87 / 6324.56 * 100, "0.7"))) and _cable(50) == 7000 and min(sold, key=_cable) == 70, says="It costs 46.87 a year more than the ideal size, which is 0.7%.")
    a("example 1, at most 60", _all(((250000 / 60, "4166.67"), (_cable(60), "6566.67"))) and all(_cable(x) > _cable(60) for x in (40, 50, 59, 59.99)), says="(d) 60 mm² at 6,566.67")
    q60, q1 = math.exp(-60 / 300), math.exp(-1 / 300)
    first = lambda q: _first_index(lambda n: 60 * (1 - q) * q ** (n - 1) < 0.05)
    a("example 2, a reading a minute", first(q60) == 28 and _all(((q60, "0.8187"), (60 * (1 - q60), "10.876"), (0.05 / 10.876, "0.004597"), (math.log(0.004597), "-5.3824"), (5.3824 / 0.2, "26.9"), (60 * q60**28, "0.22"), (80 - 60 * q60**28, "79.78"))), says="$$T_{28} = 80 - 60 \\cdot 0.8187^{28} = 80 - 0.22 = 79.78\\ °\\text{C}$$")
    a("example 2, a reading a second", first(q1) == 417 and _all(((q1, "0.99667"), (60 * (1 - q1), "0.19967"), (0.05 / 0.19967, "0.2504"), (-math.log(0.2504), "1.3847"), (1.3847 * 300, "415.4"), (60 * math.exp(-417 / 300), "14.94"), (80 - 60 * math.exp(-417 / 300), "65.06"), (417 / 60, "7"))), says="$$T = 80 - 60\\,e^{-417/300} = 80 - 14.94 = 65.06\\ °\\text{C}$$")
    a("example 2, the table", _all(((q60 / (1 - q60), "4.52"), (q1 / (1 - q1), "299.5"), (60 * (1 - q60) * q60**27, "0.0491"), (60 * (1 - q1) * q1**416, "0.0499"), (60 * (1 - q60) * q60**26, "0.0600"), (60 * q60**28, "0.22"), (60 * q1**417, "14.94"))), says="| a reading a second | 0.99667 | 299.5 | 0.0499 | 14.94 |")
    temps = [80 - 60 * q60**n for n in range(3)]
    a("example 2, the repair", _all(((0.25 * (1 - q60) / q60, "0.055"), (0.25 * (1 - q1) / q1, "0.0008"), (temps[1], "30.876"), (temps[2], "39.781"), (temps[2] - temps[1], "8.905"), (8.905 / 10.876, "0.8188"), (1 - 0.8188, "0.1812"), (0.8188 / 0.1812, "4.519"), (4.519 * 8.905, "40.24"), (39.781 + 40.24, "80.02"))), says="$$39.781 + 4.519 \\cdot 8.905 = 39.781 + 40.24 = 80.02$$")
    marks = _train_marks({1, 10, 100, 1000, 10000, 1000000})
    loss = lambda w: math.log1p(math.exp(-w))
    a("example 3, the table", _all(((marks[1], "0.500"), (marks[10], "2.263"), (marks[100], "4.589"), (marks[1000], "6.905"), (marks[10000], "9.210"), (marks[1000000], "13.816"), (loss(marks[1]), "0.4741"), (loss(marks[10]), "0.0990"), (loss(marks[100]), "0.0101"), (loss(marks[1000]), "0.00100"), (loss(marks[10000]), "0.00010"), (loss(marks[1000000]), "0.000001"), (math.log(100), "4.605"), (math.log(1000), "6.908"), (math.log(10000), "9.210"), (math.log(1000000), "13.816"))), says="| weight w | 0.500 | 2.263 | 4.589 | 6.905 | 9.210 | 13.816 |")
    stops = [_train_stop(tol) for tol in (1e-4, 1e-6, 1e-8)]
    chance = lambda w, x=0.2: 1 / (1 + math.exp(-w * x))
    a("example 3, three runs", [n for n, _ in stops] == [102, 1003, 10004] and _all(((stops[0][1], "4.61"), (stops[1][1], "6.91"), (stops[2][1], "9.21"), (chance(stops[0][1]), "0.715"), (chance(stops[1][1]), "0.799"), (chance(stops[2][1]), "0.863"), (stops[0][1], "4.609"), (0.2 * 4.609, "0.9218"), (1 / (1 + math.exp(-0.9218)), "0.715"))) and 15.9 < 36.8 / math.log(10) < 16.1, says="The three runs stop at step 102 with w = 4.61, at step 1,003 with w = 6.91, and at step 10,004 with w = 9.21.")
    pen = lambda w: math.log1p(math.exp(-w)) + 0.005 * w * w
    lo, hi = 0.0, 12.0
    for _ in range(200):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, m2) if pen(m1) < pen(m2) else (m1, hi)
    held = _train_marks({100, 500, 5000}, decay=0.01)
    a("example 3, the penalty", _all(((pen(3), "0.0936"), (pen(3.3), "0.0907"), (pen(3.4), "0.0906"), (pen(3.5), "0.0910"), (pen(4), "0.0981"), (lo, "3.36"), (pen(lo), "0.0906"), (math.log(2), "0.693"), (0.005 * 144, "0.72"), (held[100], "3.343"), (held[500], "3.359"), (held[5000], "3.359"), (chance(held[500]), "0.662"))) and pen(0) == math.log(2) and all(pen(w) > pen(0) for w in (-12.0, 12.0, -30.0, 30.0)), says="It is at 3.343 after 100 steps and at 3.359 after 500")
    a(1, True, says="(a) sup 3, not a member; inf −2, a member. (b) sup 3, a member; inf 2, not a member. (c) sup 1 and inf −1, neither a member. (d) sup 3 and inf −3, neither a member. (e) sup 3 and inf 2, neither a member. (f) sup 7 and inf −7, both members.")
    a(2, (3 - 1) ** 2 - 4 == 0 and (5 - 2) ** 2 - 4 == 5 and max((x - 2) ** 2 - 4 for x in (0, 1, 2, 3, 4, 5)) == 5 and min((x - 2) ** 2 - 4 for x in (0, 1, 2, 3, 4, 5)) == -4, says="(a) max 5 at x = 5, min −4 at x = 2. (b) max 1 at x = 0; inf 0, not reached. (c) min 0.5 at x = 2; no upper bound. (d) min 0; sup 1, not reached. (e) max 1 at x = π/2; inf 0, not reached. (f) max 1 at x = 0; inf 0, not reached.")
    part = lambda n: sum(F(1, k * 3**k) for k in range(1, n + 1))
    a(3, _all(((part(5), "0.405144"), (F(1, 5 * 3**5), "0.000823"), (part(5) + F(1, 2 * 5 * 3**5), "0.405556"), (part(7), "0.405438"), (math.log(1.5), "0.405465"))) and all(F(1, (n + 1) * 3 ** (n + 1)) / F(1, n * 3**n) < F(1, 3) for n in range(1, 30)) and part(5) < math.log(1.5) < part(5) + F(1, 2 * 5 * 3**5) and all(math.log(2 * n) - math.log(n) > 0.69 for n in (10, 10**6)), says="(a) Yes, yes, yes. (b) Yes, no, no. (c) Yes, yes, yes. (d) No, no, no.")
    a(4, sorted({round(0.3 * n % 1, 6) for n in range(1, 200)}) == [round(k / 10, 6) for k in range(10)] and sorted({round(math.cos(n * math.pi / 2)) for n in range(1, 50)}) == [-1, 0, 1], says="(a) 1 and −1. (b) −1, 0 and 1. (c) 0, 0.1, 0.2, …, 0.9. (d) Only 0.")
    flow = lambda v: v / (5 + v + 0.08 * v * v)
    v_best = math.sqrt(62.5)
    a(5, _all(((flow(10), "0.435"), (v_best, "7.906"), (v_best * 3.6, "28.5"), (flow(v_best), "0.4415"), (flow(v_best) * 3600, "1589"), (20 / 3.6, "5.556"), (flow(20 / 3.6), "0.42654"), (450 / 1055, "0.42654"), (0.08 * (50 / 9) ** 2, "2.469"), (flow(20 / 3.6) * 3600, "1536"))) and all(flow(v) < flow(10) for v in (0.5, 1.0, 2.0, 32.0, 50.0, 300.0)) and F(50, 9) / (5 + F(50, 9) + F(8, 100) * F(50, 9) ** 2) == F(450, 1055) and F(8, 100) * F(50, 9) ** 2 == F(200, 81) and all(flow(v) < flow(v_best) for v in (7.0, 7.8, 8.0, 9.0)) and all(flow(v) < flow(20 / 3.6) for v in (1.0, 3.0, 5.0, 5.55)), says="(a) Outside the interval from 2 to 32 m/s the flow is below q(10), and inside it a largest value is reached. (b) 28.5 km/h and 1,589 cars an hour. (c) 1,536 cars an hour, at 20 km/h. (d) The supremum is still 1,536, and no permitted speed reaches it.")
    cost = lambda s: 0.60 + 0.15 * s
    a(6, 91 + 7 * F(4, 7) == 95 and _all(((cost(4 / 7), "0.6857"), (4.1 / 7, "0.5857"), (cost(4.1 / 7), "0.6879"), (cost(4.1 / 7) - cost(4 / 7), "0.00214"), (0.00214 * 50e6 / 1000, "107"))), says="(a) $$s = \\tfrac47$$, at 0.6857 a litre. (b) The infimum is 0.6857, not reached. (c) 0.00214 a litre, 107,000 a year. (d) The machine numbers that pass are a finite set, and it has a smallest member just above $$\\tfrac47$$.")
    wall = lambda n: 2.52 - 0.5 * 0.9**n
    q5 = (2.44495 - 2.43661) / (2.43661 - 2.42735)
    q4 = (2.4450 - 2.4366) / (2.4366 - 2.4273)
    a(7, _all(((wall(16), "2.42735"), (wall(17), "2.43661"), (wall(18), "2.44495"), (q5, "0.9006"), (q5, "0.90"), (1 - 0.9006, "0.0994"), (0.9006 / 0.0994, "9.06"), (math.log(0.0002), "-8.5172"), (math.log(0.9), "-0.10536"), (8.5172 / 0.10536, "80.8"), (0.5 * 0.9**17, "0.0834"), (0.91 / 0.09, "10.1"), (9.06 * 0.00926, "0.0839"), (2.43661 + 0.0839, "2.5205"), (0.0839 / 0.01, "8"), (wall(81) - wall(80), "0.0000109"), (q4, "0.9032"), (0.9032 / 0.0968, "9.33"), (9.33 * 0.0093, "0.0868"), (2.4366 + 0.0868, "2.5234"))) and _first_index(lambda n: 0.5 * 0.9**n < 0.0001) == 81 and wall(17) - wall(16) < 0.01, says="(a) q = 0.90. (b) About 0.084 to go, and a limit near 2.5205. (c) 8 tolerances. (d) After round 81, when the step is 0.0000109. (e) q = 0.9032 and a limit of 2.5234: the prediction is sensitive to rounding when q is near 1.")
    a(8, True, says="(a) Its cut-off decimals rise and stay below 0.2, so they have a least upper bound. (b) No: it contains runs of zeros of every length and never ends in zeros. (c) A rule gives a fraction within any tolerance.")
    totals = [_chords(n) for n in (1, 2, 4, 8, 16)]
    steps = [0.04619, 0.01388, 0.00350, 0.00087]
    a(9, _all(((totals[0], "1.41421"), (totals[1], "1.46040"), (totals[2], "1.47428"), (totals[3], "1.47778"), (totals[4], "1.47865"), (math.hypot(0.5, 0.25), "0.5590170"), (math.hypot(0.5, 0.75), "0.9013878"), (totals[1], "1.4604048"), (math.hypot(0.25, 0.0625), "0.25769"), (math.hypot(0.25, 0.1875), "0.31250"), (math.hypot(0.25, 0.3125), "0.40020"), (math.hypot(0.25, 0.4375), "0.50389"), (totals[1] - totals[0], "0.04619"), (totals[2] - totals[1], "0.01388"), (totals[3] - totals[2], "0.00350"), (totals[4] - totals[3], "0.00087"), (steps[1] / steps[0], "0.300"), (steps[2] / steps[1], "0.252"), (steps[3] / steps[2], "0.249"), (0.00087 / 3, "0.00029"), (1.47865 + 0.00029, "1.4789"), (math.sqrt(5) / 2 + math.asinh(2) / 4, "1.478943"), (1200 * 100**-0.25, "379"), (1200 * 0.001**-0.25, "6748"))) and all(t < 2 for t in totals) and totals == sorted(totals) and 0.25**2 + 0.1875**2 == 0.3125**2, says="(a) 1.41421, 1.46040 and 1.47428. (b) By the triangle inequality the totals rise and stay below 2, so they converge. (c) A factor near 0.25, and a length of about 1.4789 m. (d) The totals go to infinity, and the coast has no length in this model.")
    a(10, _all(((math.hypot(0.03, 0.04), "0.05"), (math.atan2(0.04, 0.03), "0.9273"), (math.pi / 2 - 0.9273, "0.6435"), (0.03 * math.sin(0.6435) + 0.04 * math.cos(0.6435), "0.0500"), (0.03 + 0.04, "0.07"))) and all(0.03 * math.sin(t) + 0.04 * math.cos(t) <= 0.05 + 1e-12 for t in (0.0, 0.5, 0.6435, 1.0, 2.0, 4.0)), says="(a) 0.05 mm, at t = 0.6435. (b) 0.07 mm. (c) The supremum of a sum is at most the sum of the suprema, with equality when both are near their tops at the same places.")
    a(11, True, says="(a) s + t is an upper bound, and for every ε a sum above s + t − ε exists. (b) An upper bound of B is one of A. (c) The mirror of the test. (d) The values of f + g are only a part of all sums f(x) + g(y).")
    y, z = _dedekind(F(7, 5)), (F(7, 5) + 2 / F(7, 5)) / 2
    a(12, y == F(1393, 985) and y * y == F(1940449, 970225) and y * y - 2 == F(-1, 970225) and rounds_to(float(y * y - 2), "-0.00000103") and z == F(99, 70) and z * z - 2 == F(1, 4900) and rounds_to(1 / 4900, "0.000204") and y * y < 2 < z * z, says="(a) Both follow by putting the terms over one bottom. (b) $$y = \\tfrac{1393}{985}$$, with $$y^2 - 2 = -0.00000103$$. (c) $$z = \\tfrac{99}{70}$$, with $$z^2 - 2 = 0.000204$$. (d) Quadratic against cubic convergence, and Dedekind's formula stays on its side of $$\\sqrt2$$.")
    a(13, True, says="(a) Take a subsequence for the first coordinate and a subsequence of it for the second. (b) The three moves of Step 6. (c) The disc is bounded and contains its rim, so limits of its points stay in it. Without the rim a limit can fall on the rim.")
    a("paper, work it", _dedekind(F(2), 3) == F(26, 15) and F(26, 15) ** 2 == F(676, 225) and F(676, 225) - 3 == F(1, 225) and _all(((26 / 15, "1.7333"), (1 / 225, "0.0044"))) and F(26, 15) < 2 and F(20, 21) > F(95, 100) and not F(19, 20) > F(95, 100), says="**Answer:** (a) $$y = \\tfrac{26}{15}$$, with $$y^2 - 3 = \\tfrac{1}{225}$$.")


# ----- 8 mixed practice -----


def _puck(v, w, steps, change=0.03):
    """Velocities of the puck after each update. w = 0 is the bare sign rule, w > 0 the ramp of that width."""
    out = []
    for _ in range(steps):
        if w == 0:
            push = (v > 0) - (v < 0)
        else:
            push = max(-1.0, min(1.0, v / w))
        v = v - change * push
        out.append(v)
    return out


def _table_g(theta, corners, ground):
    """Legs 1 and 3 touch, legs 2 and 4 hang equally high: that height, for a table turned by theta degrees."""
    t = math.radians(theta)
    h = [ground(x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)) for x, y in corners]
    return (h[1] + h[3]) / 2 - (h[0] + h[2]) / 2


def _zero_between(f, lo, hi, steps=60):
    for _ in range(steps):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (f(lo) > 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _scar(s, half=(1.5, 0.8), centre=(0.07, 0.03)):
    """Pixels of the side s entirely inside an ellipse, and pixels that hold a part of it."""
    (ha, hb), (cx, cy) = half, centre
    inside = touched = 0
    for i in range(int((cx - ha) / s) - 3, int((cx + ha) / s) + 3):
        for j in range(int((cy - hb) / s) - 3, int((cy + hb) / s) + 3):
            u0, u1, v0, v1 = (i * s - cx) / ha, ((i + 1) * s - cx) / ha, (j * s - cy) / hb, ((j + 1) * s - cy) / hb
            far = max(u0 * u0, u1 * u1) + max(v0 * v0, v1 * v1)
            du = 0 if u0 <= 0 <= u1 else min(abs(u0), abs(u1))
            dv = 0 if v0 <= 0 <= v1 else min(abs(v0), abs(v1))
            inside += far <= 1
            touched += du * du + dv * dv < 1
    return inside, touched


@page(S + "mixed-practice/")
def _(a):
    ln, sq, sin, cos, exp = math.log, math.sqrt, math.sin, math.cos, math.exp

    # 1 the hundred-year flood
    p = {n: 1 - (1 - 1 / n) ** n for n in (10, 100, 1000)}
    two = 1 - 0.99**10 - 10 * 0.01 * 0.99**9
    a(1, _all([(p[100], "0.634"), (p[10], "0.651"), (p[1000], "0.632"), (1 - 1 / math.e, "0.632"), (0.99**68, "0.5049"), (0.99**69, "0.4998"), (0.99**10, "0.90438"), (0.1 * 0.99**9, "0.09135"), (two, "0.0043")]) and rounds_to(1 - 0.90438 - 0.09135, "0.00427") and _first_index(lambda n: 0.99**n < 0.5) == 69 and round(5000 * two) == 21 and round(1 / two) == 234, says="**Answer:** (a) 0.634. (b) 0.651 and 0.632, settling on $$1 - \\tfrac1e = 0.632$$. (c) After 69 years. (d) 0.0043 at one gauge, and about 21 gauges among 5,000.")

    # 2 the rain barrel
    v = lambda h: 4.429 * sq(h)
    a(2, _all([(sq(2 * 9.81), "4.429"), (v(0.65), "3.5708"), (v(0.64), "3.5432"), (3.5708 - 3.5432, "0.0276"), (4.429 / 1.6, "2.768"), (4.429 / 0.2, "22.1"), (v(0.01), "0.443"), (v(0.80), "3.9614"), (v(0.79), "3.9366"), (3.9614 - 3.9366, "0.0248")]) and round(0.443 / 0.0248) == 18 and v(0) == 0, says="**Answer:** (a) By 0.0276 m/s, an average rate of 2.76 m/s per metre. (b) 2.768 m/s per metre. (c) The rate grows without bound, and the last centimetre takes 0.443 m/s against 0.0248. (d) The speed at h = 0 is 0. It is the rate that has no value there.")

    # 3 six claims with O
    m = 58.0
    for _ in range(80):
        m = 10 * math.log2(m)
    a(3, all(3 * n * n + 500 * n <= 4 * n * n for n in range(500, 4000)) and 3 * 499**2 + 500 * 499 > 4 * 499**2 and _all([(1 / ln(2), "1.4427"), (math.log2(1e6), "19.9"), (1e6**0.1, "3.98"), (m, "58.8"), (2**5.88, "58.9"), (ln(2), "0.693")]) and round(19.9 / 3.98) == 5 and 4e17 < 2**m < 6e17 and all(math.factorial(n + 1) // math.factorial(n) == n + 1 for n in range(1, 30)), says="**Answer:** (1) right, with C = 4 and N = 500. (2) wrong. (3) the first half right, the second wrong. (4) wrong. (5) the bound is right and the conclusion wrong below about $$5 \\cdot 10^{17}$$. (6) wrong.")

    # 4 the puck that trembles
    bare = _puck(0.02, 0, 6)
    a(4, close(0.6 / 0.2 * 0.01, 0.03) and all(close(x, y) for x, y in zip(bare, [-0.01, 0.02] * 3)) and close(1 - 0.03 / 0.05, 0.4) and abs(_puck(0.02, 0.05, 60)[-1]) < 1e-12 and all(close(abs(x), y, abs_=1e-9) for x, y in zip(_puck(0.02, 0.01, 40)[-4:], [0.01, 0.02] * 2)) and abs(_puck(0.02, 0.016, 4000)[-1]) < 1e-9 and abs(_puck(0.02, 0.014, 4000)[-1]) > 0.005 and close(0.03 / 2, 0.015) and all(x >= 0 for x in _puck(0.02, 0.03, 50)), says="**Answer:** (a) −0.6 from the right, 0.6 from the left, no limit, value 0: a jump. (b) The velocity alternates between −0.01 and 0.02 for ever. (c) Continuous, and with w = 0.05 the velocity is multiplied by 0.4 at each update and goes to 0. (d) With w = 0.01 the trembling returns. The puck comes to rest exactly for w > 0.015.")

    # 5 the log of a lift
    r = [0, 0.8, 1.6, 2.4, 2.5, 2.5, 2.5, 2.02, 1.22, 0.42, 0]
    lo, hi = sum(min(x, y) for x, y in zip(r, r[1:])), sum(max(x, y) for x, y in zip(r, r[1:]))
    a(5, close(lo, 13.46) and close(hi, 18.46) and close(hi - lo, 5.0) and [n for n in range(1, 10) if lo <= 3.2 * n <= hi] == [5] and [n for n in range(1, 10) if lo <= 2.6 * n <= hi] == [6, 7] and close(2.6 / 5.0, 0.52), says="**Answer:** (a) Between 13.46 m and 18.46 m, if the speed stays between neighbouring readings. (b) Five floors. (c) At least every 0.52 s, for example twice a second.")

    # 6 a colleague's six limits
    a(6, _all([(sq(1000**2 + 6000) - 1000, "2.9955"), ((1 + 1e-6) ** 1000, "1.0010"), (sin(0.003) / sin(0.005), "0.60000"), (0.001 * ln(0.001), "-0.0069")]) and close(sin(3 * math.pi / 2) / sin(5 * math.pi / 2), -1) and close((2.001**2 - 4) / 0.001, 4.001) and abs((3e6 + sin(1e6)) / 1e6 - 3) < 1e-5 and abs(sq(1e12 + 6e6) - 1e6 - 3) < 1e-4, says="**Answer:** (1) 3. (2) $$\\tfrac35$$, by $$\\tfrac{\\sin u}{u} \\to 1$$. (3) 1. (4) 4. (5) 3. (6) 0, because the power beats the logarithm. Lines (2) and (6) have a right result with a wrong reason, and the other four are wrong.")

    # 7 the wobbly table
    ground = lambda x, y: 0.02 * sin(1.3 * x + 0.4) + 0.015 * cos(2.1 * y - x) + 0.01 * x * y
    square = [(0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5), (0.5, -0.5)]
    long = [(1.0, 0.4), (-1.0, 0.4), (-1.0, -0.4), (1.0, -0.4)]
    firm = _zero_between(lambda t: _table_g(t, square, ground), 0, 90)
    a(7, all(close(_table_g(t + 90, square, ground), -_table_g(t, square, ground), abs_=1e-12) for t in range(0, 360, 7)) and abs(_table_g(firm, square, ground)) < 1e-12 and 0 < firm < 90 and all(close(_table_g(t + 180, long, ground), _table_g(t, long, ground), abs_=1e-12) for t in range(0, 360, 7)) and not close(_table_g(100, long, ground), -_table_g(10, long, ground), abs_=1e-6), says="**Answer:** (a) g changes sign over a quarter turn and is continuous, so it is 0 at some angle in between. (b) In the continuity of g, which a step can break. (c) No. (d) No: a half turn brings g back to its own value, and the argument shows nothing.")

    # 8 the magnitude of a star
    mag = lambda q: -2.5 * math.log10(q)
    a(8, _all([(10**-0.004, "0.99083"), (10**0.004, "1.00925"), (ln(10), "2.3026"), (2.5 / ln(10), "1.0857"), (1.0857 * 0.01, "0.0109"), (0.01 / 1.0857 * 100, "0.921"), (mag(2002 / 2000), "-0.0011"), (mag(22 / 20), "-0.103"), (mag(18 / 20), "0.114"), (1.00925 * 0.99083, "1.0000"), ((1 - 10**-0.004) * 100, "0.917"), ((10**0.004 - 1) * 100, "0.925")]) and round((1.0857 - 1) * 100) == 9, says="**Answer:** (a) To within 0.917%. (b) From $$\\ln(1 + u) \\approx u$$: the error is about 1.0857 u, so 1% gives 0.011. (c) 0.0011 for the bright star and up to 0.114 for the faint one. (d) No. In counts the tolerance shrinks with F, and only in percent is it the same for all stars.")

    # 9 four programs and their logs
    k = _first_index(lambda j: 0.1 * 0.9 ** (j - 1) < 0.001)
    harmonic = lambda n: sum(1 / j for j in range(1, n + 1))
    d = [3.0]
    for _ in range(3):
        d.append((d[-1] + 7 / d[-1]) / 2)
    a(9, [3 + 1 - 0.5**j for j in range(5)] == [3.0, 3.5, 3.75, 3.875, 3.9375] and _all([(2 + 1 - 0.9**j, s) for j, s in enumerate(["2.0000", "2.1000", "2.1900", "2.2710", "2.3439"])]) and close(9 * 0.0729, 0.6561) and rounds_to(3 - 0.9**k, "2.991") and rounds_to(0.9**k, "0.009") and _all([(harmonic(j + 1), s) for j, s in enumerate(["1.0000", "1.5000", "1.8333", "2.0833", "2.2833", "2.4500"])]) and _all([(1 / 3 / 0.5, "0.667"), (0.2 / 0.25, "0.8"), (1 / 6 / 0.2, "0.833")]) and rounds_to(harmonic(1001), "7.486") and rounds_to(harmonic(10001), "9.788") and _all([(d[1], "2.666667"), (d[2], "2.645833"), (d[3], "2.645751"), (2.666667 - 3, "-0.333333"), (2.645833 - 2.666667, "-0.020834"), (2.645751 - 2.645833, "-0.000082"), (0.020834 / 0.333333, "0.0625"), (0.000082 / 0.020834, "0.0039"), (2.645751**2, "7.00000"), (sq(7), "2.645751")]), says="**Answer:** A: limit 4, off by less than 0.001. B: limit 3, off by about 0.009. C: no limit, and the reported 7.486 means nothing. D: limit 2.645751, which is $$\\sqrt7$$, and the report is right to all digits.")

    # 10 tree rings
    c = 25 / math.pi
    w = lambda rad: sq(rad * rad + c) - rad
    a(10, _all([(c, "7.958"), (w(5), "0.741"), (w(20), "0.198"), (w(50), "0.080"), (c / 2, "3.979"), (3.979 / 5, "0.796"), (3.979 / 20, "0.199"), (3.979 / 50, "0.0796"), (math.pi * (5.741**2 - 25), "25.0"), ((c / 40 / w(20) - 1) * 100, "0.5"), ((c / 100 / w(50) - 1) * 100, "0.08")]) and round((c / 10 / w(5) - 1) * 100) == 7 and all(c / (2 * rad) > w(rad) for rad in range(1, 200)), says="**Answer:** (a) 7.4 mm, 2.0 mm and 0.8 mm. (b) The width goes to 0, and width times radius goes to 3.979 cm². (c) $$w \\approx \\tfrac{3.979}{r}$$, always a little too high: by 7%, 0.5% and 0.08%. (d) Thinner rings are what constant growth looks like on a thicker trunk.")

    # 11 five sentences about a cruise control
    speeds = {
        "P": lambda n: 100 + 20 / n,
        "Q": lambda n: 100 if n >= 30 else 60 + n,
        "R": lambda n: 100 + 5 * (-1) ** n,
        "S": lambda n: 100 if n % 2 == 0 else 105,
        "T": lambda n: 100 + n,
    }
    tail = {name: [abs(f(n) - 100) for n in range(10**4, 2 * 10**4)] for name, f in speeds.items()}
    row = lambda test: "".join("y" if test(tail[name]) else "n" for name in "PQRST")
    a(11, row(lambda t: max(t) < 0.01) == "yynnn" and row(lambda t: max(t) == 0) == "nynnn" and row(lambda t: min(t) < 0.01) == "yynyn" and row(lambda t: max(t) >= 0.01) == "nnyyy" and row(lambda t: max(t) < 1000) == "yyyyn", says="**Answer:** (a) Settles on 100, is exactly 100 in the end, keeps coming back near 100, keeps being off, is bounded. (b) As in the table. (c) (D) is the opposite of (A). (B) gives (A), and (A) gives (C) and (E).")

    # 12 is there a best value
    cost = lambda x: 0.02 * x + 450 / x
    a(12, close(cost(150), 6) and close(cost(100), 6.5) and 450 / 60 == 7.5 and close(0.02 * 400, 8) and rounds_to(450 / 140, "3.214") and rounds_to(cost(140), "6.014") and close(cost(160), 6.0125) and all(cost(x) >= 6 for x in range(60, 401)) and all(n / (n + 1) < 1 for n in range(1, 500)) and 3600 / 2 == 1800 and min((n * (5 if n < 100 else 4), n) for n in range(90, 300)) == (400, 100) and 90 * 5 == 450, says="**Answer:** (a) Yes, by the extreme value theorem. (b) Yes, after boxing: 6 at x = 150. (c) No: the supremum 1 is not reached. (d) No: the infimum 1,800 s is not reached. (e) Yes: 100 boxes for 400, although the cost has a jump. (f) Yes for the computer, no for the real numbers.")

    # 13 eight limits
    a(13, _all([((3.01**3 - 27) / (3.01**2 - 9), "4.5075"), ((sq(1.01) - sq(0.99)) / 0.01, "1.0000"), (100 * sin(0.02), "1.9999"), (sq(4 * 1000**2 + 1000) - 2000, "0.24998"), ((1 - 3 / 10000) ** 20000, "0.00248"), (exp(-6), "0.0025"), ((2**100 + 3**100) ** 0.01, "3.0000")]) and 27 / 6 == 4.5 and abs(1e-4**2 * cos(1e4)) <= 1e-8 and close((1.001**2 - 1) / abs(1.001 - 1), 2.001) and close((0.999**2 - 1) / abs(0.999 - 1), -1.999), says="**Answer:** (a) 4.5. (b) 1. (c) 2. (d) $$\\tfrac14$$. (e) $$e^{-6} = 0.0025$$. (f) 0. (g) No limit: 2 from the right and −2 from the left. (h) 3.")

    # 14 the bulge of a canal
    R = 6371000.0
    x = 10000 / (2 * R)
    a(14, _all([(x, "0.00078481"), (cos(x), "0.99999969204"), (R * (1 - cos(x)), "1.962"), (100**2 / (8 * R) * 1000, "0.196"), (sq(8 * R * 0.001), "226")]) and round(cos(100 / (2 * R)), 10) == 1.0 and close(2 * R * sin(100 / (4 * R)) ** 2, 100**2 / (8 * R), rel=1e-6) and close(2 * R * sin(10000 / (4 * R)) ** 2, R * (1 - cos(x)), rel=1e-6) and close((2 * 226) ** 2 / 226**2, 4), says="**Answer:** (a) 1.962 m. (b) The cosine differs from 1 only beyond the tenth digit, so the subtraction gives 0. (c) $$s \\approx \\tfrac{d^2}{8R}$$, or exactly $$s = 2R \\sin^2\\tfrac{d}{4R}$$: 0.196 mm for 100 m. (d) It grows fourfold, and it is 1 mm for 226 m.")

    # 15 compressor, cheap copy and noise gate
    comp = lambda q: q if q <= 0.5 else 0.5 + (q - 0.5) / 4
    cheap = lambda q: q if q <= 0.5 else q / 4
    gate = lambda q: 0 if q < 0.05 else q
    ramp = lambda q: 0 if q <= 0.04 else 3 * (q - 0.04) if q < 0.06 else q
    a(15, close(cheap(0.5) - cheap(0.5 + 1e-12), 0.375) and close(gate(0.05) - gate(0.05 - 1e-12), 0.05) and all(close(cheap(q / 100) + 0.375, comp(q / 100)) for q in range(51, 101)) and close(ramp(0.06 - 1e-12), 0.06) and ramp(0.04) == 0 and all(abs(ramp((q + 1) / 1000) - ramp(q / 1000)) <= 0.003 + 1e-12 for q in range(0, 100)) and all(abs(comp((q + 1) / 1000) - comp(q / 1000)) <= 0.001 + 1e-12 for q in range(0, 1000)), says="**Answer:** (a) The compressor is continuous. The copy jumps by 0.375 at 0.5 and the gate by 0.05 at 0.05. (b) Add 0.375, which gives the compressor. (c) By 0.375 at the copy and 0.05 at the gate, against 0.00125 at the compressor. (d) y = 3 (x − 0.04) between 0.04 and 0.06, and the output then moves by at most 0.003.")

    # 16 counting solutions
    f5 = lambda q: q - 5 * sin(q)
    f78 = lambda q: q - 7.8 * sin(q)
    grid = [j / 1000 for j in range(1, 9001)]
    crossings = [_zero_between(f78, lo_, hi_) for lo_, hi_ in zip(grid, grid[1:]) if f78(lo_) * f78(hi_) < 0]
    a(16, _all([(_zero_between(f5, 2, 3), "2.596"), (f5(2.5), "-0.492"), (f5(2.6), "0.022"), (f5(2.55), "-0.238"), (f5(2.575), "-0.109"), (f5(2.5875), "-0.043"), (f5(2.59375), "-0.0105"), (f5(2.596), "0.0014"), (f5(2.595), "-0.0039"), (math.acos(0.2), "1.369"), (sin(1.369), "0.980"), (sin(2.596), "0.51892"), (5 * 0.51892, "2.5946"), (f78(7), "1.876"), (f78(7.6), "0.050"), (f78(7.7), "-0.008"), (f78(7.8), "0.011"), (f78(8), "0.283")]) and all(f5(j / 100) < 0 for j in range(1, 158)) and all(f5(j / 100) > 0 for j in range(315, 501)) and len(crossings) == 3 and _all(list(zip(crossings, ["2.778", "7.674", "7.777"]))) and [j for j in range(9) if f78(j) * f78(j + 1) < 0] == [2], says="**Answer:** (a) Exactly three, once a box, the symmetry and a reason on each stretch are added. (b) 2.596. (c) At least seven: the table missed two solutions near 7.674 and 7.777, and their mirror images.")

    # 17 the van fleet
    e_a = lambda n: F(20 * n, 40 + 20 * n)
    e_b = lambda n: F(20 * n, max(40 - 5 * n, 0) + 20 * n)
    a(17, all(e_a(n) == F(n, n + 2) for n in range(1, 300)) and _first_index(lambda n: e_a(n) >= F(9, 10)) == 18 and _first_index(lambda n: e_a(n) >= F(99, 100)) == 198 and all(e_a(n) < 1 for n in range(1, 3000)) and all(e_b(n) == F(20 * n, 40 + 15 * n) for n in range(1, 9)) and _first_index(lambda n: e_b(n) == 1) == 8 and rounds_to(17 / 19, "0.895") and rounds_to(140 / 145, "0.966"), says="**Answer:** (a) $$\\tfrac{n}{n+2}$$, with the limit 1, at 90% in year 18 and at 99% in year 198. (b) No. (c) $$\\tfrac{20n}{40 + 15n}$$ up to year 8, and exactly 100% from year 8 on. (d) Right for plan A only, and \"approaches\" never implies \"does not reach\".")

    # 18 the sticker album
    a(18, _all([(ln(600), "6.3969"), (6.3969 + 0.5772, "6.9741"), (ln(2), "0.693"), (harmonic(10), "2.929"), (ln(1200) + 0.5772, "7.6673"), (9201 / 4184, "2.20"), (ln(60) + 0.5772, "4.6715"), (harmonic(60), "4.6799")]) and round(600 * 6.9741) == 4184 and round(600 * harmonic(600)) == 4185 and round(600 * ln(2)) == 416 and round(600 * 2.929) == 1757 and round(1757 / 4184 * 100) == 42 and round(1200 * 7.6673) == 9201 and round(600 * 4.6715) == 2803 and round(2803 / 4184 * 100) == 67 and round(600 * 4.6799) == 2808, says="**Answer:** (a) About 4,184 stickers. (b) About 416 for the first half, and 1,757 for the last ten. (c) By the factor 2.20, the order being n ln n. (d) About 67%.")

    # 19 two logs
    level = lambda t: 11.60 + 0.05 * t if t < 6 else 12.20 + 0.05 * (t - 6)
    a(19, close(level(6 - 1e-9), 11.90, rel=1e-8) and close(level(6), 12.20) and close(level(8), 12.30) and close(level(10), 12.40) and close(level(2), 11.70) and close(level(2) + 0.30, 12.00) and all(level(t / 10) + 0.30 < 12.2 for t in range(0, 60)), says="**Answer:** (a) At 6: 11.90 from the left, 12.20 from the right, value 12.20, no limit. At 8: limit 12.30, value 12.60. (b) Both breaks belong to the instrument. (c) Yes, at day 2. (d) No. The balance really jumps, and the theorem needs continuity.")

    # 20 the cosine key
    xs = [1.0]
    for _ in range(12):
        xs.append(cos(xs[-1]))
    fixed = _zero_between(lambda q: cos(q) - q, 0, 1)
    in_degrees = _zero_between(lambda q: cos(math.radians(q)) - q, 0, 1)
    a(20, _all(list(zip(xs[1:], "0.5403 0.8576 0.6543 0.7935 0.7014 0.7640 0.7221 0.7504 0.7314 0.7442 0.7356 0.7414".split()))) and _all([(fixed, "0.739"), (cos(1) - 1, "-0.46"), (sin(1), "0.8415"), (in_degrees, "0.99985")]) and 0.7356 < fixed < 0.7442 and all(close(cos(p_) - cos(q_), 2 * sin((p_ + q_) / 2) * sin((q_ - p_) / 2)) for p_, q_ in [(0.2, 0.9), (0.7, 0.75), (0.1, 1.0)]) and all(abs(xs[j + 1] - fixed) <= 0.8415 * abs(xs[j] - fixed) for j in range(12)), says="**Answer:** (a) 0.739, the solution of x = cos x. (b) g(x) = cos x − x falls from 1 to −0.46 between 0 and 1 and has no zero elsewhere. (c) By $$\\cos a - \\cos b = 2 \\sin u \\sin w$$ the gap to the limit shrinks by a factor of at most 0.8415 at each press. (d) Between 0.7356 and 0.7442. (e) Degrees: the fixed point of the cosine in degrees is 0.99985.")

    # 21 three ways to 1.02 to the power 30
    a(21, _all([(1.02**30, "1.8114"), (exp(0.6), "1.8221"), (0.6 / 1.02, "0.5882"), (exp(0.5882), "1.8007"), (1.0001**30, "1.0030044"), (exp(0.003), "1.0030045"), (3000 * 0.0004 / 1.02, "1.18"), ((1.8221 / 1.8007 - 1) * 100, "1.2"), ((1.8221 / 1.8114 - 1) * 100, "0.6"), ((1 - 1.6 / 1.8114) * 100, "11.7"), (exp(60) / 1e26, "1.14"), (1.02**3000 / 1e25, "6.3"), (exp(60) / 1.02**3000, "1.8")]) and 0.5882 < 30 * ln(1.02) < 0.6 and close(1 + 30 * 0.02, 1.6) and 1 + 3000 * 0.02 == 61 and close(1 + 30 * 0.0001, 1.003), says="**Answer:** (a) Ben replaces ln(1 + x) by x, and Ada also replaces $$e^u$$ by 1 + u. Ben is high by at most 1.2%, in fact 0.6%. (b) Over 30 days all agree, 1.0030. Over 3,000 generations Ada gives 61, Ben $$1.14 \\cdot 10^{26}$$, and the truth is $$6.3 \\cdot 10^{25}$$. (c) Ada needs nx small, Ben needs n x² small.")

    # 22 a burn scar on three grids
    a(22, _scar(0.25) == (44, 82) and _scar(0.03) == (4038, 4344) and _scar(0.01) == (37210, 38124) and _all([(44 * 0.0625, "2.750"), (82 * 0.0625, "5.125"), (38 * 0.0625, "2.375"), (4038 * 0.0009, "3.634"), (4344 * 0.0009, "3.910"), (306 * 0.0009, "0.275"), (37210 * 0.0001, "3.721"), (38124 * 0.0001, "3.812"), (914 * 0.0001, "0.091"), (2.375 / 0.25, "9.5"), (0.275 / 0.03, "9.2"), (0.091 / 0.01, "9.1"), (0.01 / 9.1, "0.0011"), (math.pi * 1.5 * 0.8, "3.77")]) and close(100**-0.5, 0.1), says="**Answer:** (a) 2.750 to 5.125, 3.634 to 3.910 and 3.721 to 3.812 km². (b) The gap is about 9.2 km times the side of the pixel, because the number of edge pixels is proportional to $$\\tfrac{1}{s}$$, and a pixel of about 1 m would be needed. (c) The supremum of the lower bounds, which equals the infimum of the upper bounds. (d) Like $$s^{0.5}$$ the gap still closes, slowly. Like $$s^{0}$$ it never closes, and there is no area.")

    # 23 a proof that proves too much
    a(23, all(1 / F(1, n + 1) == n + 1 and 0 < F(1, n + 1) <= 1 for n in range(1, 200)), says="**Answer:** (a) $$f(x) = \\tfrac1x$$. (b) Step (3): the limit c can be 0, which is outside the interval. (c) Close the interval, or demand that f has a limit at 0 from the right.")

    # 24 the readers of an article
    rate = lambda t: 4000 * t * 2 ** (-t)
    a(24, rate(1) == 2000 and _all([((ln(2) / 2) ** 2, "0.1201"), (rate(1.3), "2,111.9"), (rate(1.4), "2,122.0"), (rate(1.45), "2,122.9"), (rate(1.5), "2,121.3"), (rate(15), "1.83"), (rate(16), "0.977"), (rate(15.5), "1.338"), (rate(15.75), "1.143"), (rate(15.875), "1.057"), (rate(15.9375), "1.016"), (rate(15.96875), "0.996"), (1 / ln(2), "1.443"), (rate(17), "0.52"), (_zero_between(lambda t: rate(t) - 1, 15, 16), "15.96")]) and 4000 / 0.1201 <= 33310 and 33310 / 17 < 2000 < 33310 / 16 and all(rate(t / 100) < rate((t - 1) / 100) for t in range(146, 3000)) and all(2**t >= 0.1201 * t * t for t in range(0, 60)) and round((1.45 - 1) * 60) == 27 and 15.94 < _zero_between(lambda t: rate(t) - 1, 15, 16) < 15.97, says="**Answer:** (a) It goes to 0. (b) v(1) = 2,000, and $$v(t) \\le \\tfrac{33{,}310}{t}$$ is below that from t = 17 on, so the largest value on the closed interval from 0 to 17 is the largest overall. (c) About 2,123 readers an hour near 1.45 hours. The table proves \"at least 2,122.9\" and nothing about what lies between its rows. (d) From about 15.96 hours on, because the rate falls for all t above 1.443.")


# ----- 8 paper lab -----


def _bolzano(test, u, d, questions):
    """Bolzano's questions without the repeated ones: the answers and the last u."""
    answers, step = [], F(d)
    for _ in range(questions):
        step /= 2
        if test(u + step):
            u += step
            answers.append(1)
        else:
            answers.append(0)
    return answers, u


def _append_cost(k):
    m = k - 1
    return k if m >= 1 and m & (m - 1) == 0 else 1


def _knuth(n):
    """Harmonic sum, both exponents of Knuth's derivation, the ratio of its two sides minus 1, and (ln n)^3 / n^2."""
    h = math.fsum(1 / k for k in range(1, n + 1))
    first = h * math.log1p(h / n)
    last = (math.log(n) + 0.5772156649015329) ** 2 / n
    return h, first, last, math.expm1(first - last), math.log(n) ** 3 / n**2


@page(S + "paper-lab/")
def _(a):
    ln, sq, sin, cos, exp, pi = math.log, math.sqrt, math.sin, math.cos, math.exp, math.pi
    gamma = 0.5772156649015329
    s = lambda x: sin(1 / x) if x else 0.0

    # 1 two readings of the definition
    zeros = [1 / (k * pi) for k in (1, 10, 1000)]
    ones = [1 / (pi / 2 + 2 * k * pi) for k in (0, 1, 2)]
    foot = lambda x: x + sq((1 - x) * (2 - x))
    a(1, _all([(zeros[0], "0.318"), (zeros[1], "0.0318"), (zeros[2], "0.000318"), (ones[0], "0.637"), (ones[1], "0.127"), (ones[2], "0.0707"), (0.99 + sq(0.0101), "1.0905"), (0.9999 + sq(0.00010001), "1.0099"), (foot(0.99), "1.0905"), (foot(0.9999), "1.0099"), (1 - foot(0.9999), "-0.0099")]) and all(abs(s(z)) < 1e-9 for z in zeros) and all(close(s(o), 1) for o in ones) and (1 - 1.5) * (2 - 1.5) == -0.25 and foot(1) == 1 and close(0.7**2, 0.49) and s(zeros[0]) < 0.5 < s(ones[1]) and ones[1] < zeros[0], says="**Answer:** (a) For every ε > 0 there is a δ > 0 so that every ω with $$\\lvert\\omega\\rvert < \\delta$$ gives $$\\lvert f(x + \\omega) - f(x)\\rvert < \\varepsilon$$. (b) Reading B calls s continuous at 0, reading A does not. (c) Reading A, and under B the step would not be allowed. (d) Between 1 and 2 the function has no values. At 1 and at 2 it is continuous from one side.")

    # 2 skips no value
    t = lambda x: -sin(1 / x) if x else 1.0
    crest = [1 / (pi / 2 + 2 * k * pi) for k in (5, 50, 500)]
    trough = [1 / (3 * pi / 2 + 2 * k * pi) for k in (5, 50, 500)]
    a(2, all(close(s(c), 1) and close(s(d), -1) and d < c for c, d in zip(crest, trough)) and trough[2] < 0.001 and all(abs(s(x) + t(x)) < 1e-12 for x in (0.1, -2, 0.37, 1e-3)) and s(0) + t(0) == 1 and all(-1 <= v <= 1 for v in (t(0), t(0.3), s(0), s(-0.7))), says="**Answer:** (a) Away from 0 by the intermediate value theorem. Near 0 the function takes every value from −1 to 1 in every interval, however short. (b) s + t is 0 everywhere except at 0, where it is 1, and it skips every value between. (c) Put φ = M for one direction and g = f − φ for the other.")

    # 3 the principle of zero or infinity
    b3 = lambda x: (x - 2) * (x + 1)
    j = lambda x: x - 1 if x < 0 else x + 1
    h3 = lambda x: 1 / (3 - x)
    a(3, 2 + sq(b3(2)) == 2 and -1 + sq(b3(-1)) == -1 and (b3(0), b3(0.5), b3(1)) == (-2, -2.25, -2) and all(b3(-1 + 3 * k / 100) < 0 for k in range(1, 100)) and (j(-1), j(2)) == (-2, 3) and min(abs(j(-1 + 3 * k / 1000)) for k in range(1001)) >= 1 and j(0) == 1 and _all([(h3(2), "1"), (h3(4), "-1"), (h3(2.9), "10"), (h3(2.99), "100"), (h3(3.01), "-100"), (h3(3.1), "-10"), (math.tan(1), "1.5574"), (math.tan(2), "-2.1850"), (math.tan(1) - 1, "0.557"), (math.tan(2) - 2, "-4.185")]) and 1 < pi / 2 < 2, says="**Answer:** (a) The values are 2 and −1, and between −1 and 2 the function has no real value. (b) For example x − 1 below 0 and x + 1 from 0 on. (c) 1 and −1, and 10, 100, −100, −10. The sizes grow without bound near 3 and the sign flips, and at 3 there is no value. (d) The theorem itself. (e) The state of infinity: the sign of tan x − x flips at π/2, where there is no value.")

    # 4 no neighbours
    f4 = lambda x: 1 - x
    a(4, (0.9 + 1) / 2 == 0.95 and close((0.999 + 1) / 2, 0.9995) and f4(0.95) > 0 and f4(0.9995) > 0 and close(f4(1.05), -0.05) and close(f4(0.99), 0.01) and f4(1) == 0 and math.nextafter(1.0, 2.0) > 1.0 and (1.0 + math.nextafter(1.0, 2.0)) / 2 in (1.0, math.nextafter(1.0, 2.0)), says="**Answer:** (a) No last positive place and no first negative place. One zero, at x = 1. (b) Machine numbers have neighbours, so a halving program ends with two of them and opposite signs. (c) U = 1, and f(U) = 0.")

    # 5 the geometric series of his paragraph 5
    his = _first_index(lambda k: 40 * 0.95**k < 0.001)
    sharp = _first_index(lambda k: 20 * 0.95**k < 0.001)
    stop = _first_index(lambda k: 0.95**k < 0.001)
    a(5, his == 207 and sharp == 194 and stop == 135 and his - sharp == 13 and _all([(ln(0.000025), "-10.5966"), (ln(0.95), "-0.051293"), (10.5966 / 0.051293, "206.59"), (40 * 0.95**206, "0.00103"), (40 * 0.95**207, "0.00098"), (ln(0.00005), "-9.9035"), (9.9035 / 0.051293, "193.08"), (0.95**135, "0.0009833"), (0.95**134, "0.0010351"), (0.0009833 / 0.05, "0.01967"), (19 * 0.0010351, "0.01967"), (20 * 0.95**194, "0.00095"), (20 * 0.95**193, "0.001004")]) and close(sum(0.95**k for k in range(194)), 20 * (1 - 0.95**194)) and all(close(a0 * e**(r + 1) * (1 - e**m) / (1 - e), sum(a0 * e**k for k in range(r + 1, r + m + 1))) and abs(a0 * e**(r + 1) * (1 - e**m) / (1 - e)) < abs(a0 * e**(r + 1)) * 2 / (1 - e) for a0, e, r, m in ((1, 0.9, 5, 7), (3, -0.8, 4, 3), (2, -0.5, 2, 1))), says="**Answer:** (a) Subtract the two values. (b) From $$1 - e^{\\,s} < 2$$, which is needed for a negative ratio. (c) 207 terms by his bound, 194 by the sharper one. (d) 0.01967, almost twenty times the tolerance, as the rule \"rest ≤ q/(1 − q) times the last step\" says.")

    # 6 the condition, and the series 1/2 + 1/3 + ...
    part = [sum(1 / k for k in range(2, m + 1)) for m in range(2, 32)]  # part[i] ends with the term 1/(i + 2)
    shown = ["1.0833", "1.2833", "1.4500", "1.5929", "1.7179", "1.8290", "1.9290", "2.0199"]
    run, n10 = 0.0, 1
    while run <= 10:
        n10 += 1
        run += 1 / n10
    a(6, _all(list(zip(part[2:10], shown))) and F(1, 2) + F(1, 3) + F(1, 4) == F(13, 12) and part[1] < 1 < part[2] and part[8] < 2 < part[9] and _all([(1.0833 + 0.2, "1.2833"), (1.2833 + 0.1667, "1.4500"), (1.45 + 0.1429, "1.5929"), (1.5929 + 0.125, "1.7179"), (1.7179 + 0.1111, "1.8290"), (1.829 + 0.1, "1.9290"), (1.929 + 0.0909, "2.0199"), (part[28], "2.9950"), (part[29], "3.0272"), (exp(3.4228), "30.7"), (1 / 5 + 1 / 6 + 1 / 7 + 1 / 8, "0.6345"), (2 * exp(10), "44053")]) and n10 == 33617 and abs(exp(10.4228) - 33600) < 50 and abs(exp(20.4228) / 1e6 - 740) < 5 and all(sum(1 / k for k in range(m + 1, 2 * m + 1)) >= 0.5 for m in (1, 4, 50, 1000)) and all(sum(1 / k for k in range(2, m + 1)) > ln((m + 1) / 2) for m in (2, 10, 500)), says="**Answer:** (a) For every d > 0 there is an n so that $$\\lvert F_{n+r} - F_n\\rvert < d$$ for every r ≥ 1. It is the Cauchy criterion of lesson 8.9. (b) It passes 1 with the 3rd term, 2 with the 10th, and 10 after about 33,600 terms. (c) The n terms after $$\\tfrac1n$$ add at least 0.5. (d) The value after $$\\tfrac1N$$ is above $$\\ln\\tfrac{N+1}{2}$$.")

    # 7 the proof run among fractions
    fact = math.factorial
    sn = [sum(F(1, fact(k)) for k in range(m + 1)) for m in range(9)]
    a(7, sn[1:7] == [2, F(5, 2), F(8, 3), F(65, 24), F(163, 60), F(1957, 720)] and all(0 < math.e - float(sn[m]) < 1 / (m * fact(m)) for m in range(1, 9)) and _all([(1 / (6 * 720), "0.00023"), (1957 / 720, "2.71806"), (1957 / 720, "2.718056"), (math.e, "2.718282"), (math.e - 1957 / 720, "0.000226"), (1 / 4320, "0.000231")]) and 1 / (6 * 720) < 0.001 < 1 / (5 * 120), says="**Answer:** (a) If X exists it can be computed to any accuracy, and there is at most one X. That X exists is not shown. (b) 2, 5/2, 8/3, 65/24, 163/60, 1957/720. The condition holds, the determining gives 2.71806 to within 0.001, and no fraction is the limit. (c) The proof never uses what separates the real numbers from the fractions, so it has a gap. (d) The least upper bound property, taken as given.")

    # 8 digits do not tell the kind of a number
    ones8 = lambda m: sum(F(1, 10**k) for k in range(1, m + 1))
    a(8, all(ones8(m) == (1 - F(1, 10**m)) / 9 and F(1, 9) - ones8(m) == F(1, 9 * 10**m) for m in (1, 3, 8)) and F(1, 9) - F(111, 1000) == F(1, 9000) and repr(1 / 3) == "0.3333333333333333" and 0.33333333333333331 == 1 / 3, says="**Answer:** (a) The distance is $$\\tfrac{1}{9 \\cdot 10^n}$$. (b) e is known not to be a fraction. For γ it is not known. (c) Agreement with one third to 16 digits, and nothing about \"exactly\".")

    # 9 five properties
    props = {"a": lambda x: x <= 3, "b": lambda x: x < 3, "c": lambda x: x <= 0 or x * x < 2, "d": lambda x: x < 1 or 2 < x < 3, "e": lambda x: x != 4 and 1 / (4 - x) > 0}
    grid = [k / 200 - 2 for k in range(1401)]  # from -2 to 5 in steps of 0.005

    def big_u(m):
        return next(x for x in grid if not m(x))

    us = {k: big_u(m) for k, m in props.items()}
    a(9, abs(us["a"] - 3) < 0.006 and abs(us["b"] - 3) < 0.006 and abs(us["c"] - sq(2)) < 0.006 and abs(us["d"] - 1) < 0.006 and abs(us["e"] - 4) < 0.006 and props["a"](3) and not props["b"](3) and not props["c"](sq(2) + 1e-9) and props["d"](2.5) and not props["d"](1.05) and not props["a"](3.05) and rounds_to(1.41**2, "1.9881") and rounds_to(1.42**2, "2.0164") and rounds_to(sq(2), "1.41421"), says="**Answer:** (a) U = 3, and 3 is the greatest x with M. (b) U = 3, no greatest x. (c) U = 1.41421…, no greatest x. (d) U = 1, no greatest x, and numbers above U have M. (e) U = 4, no greatest x. (f) U is the least upper bound of S and belongs to S, so it is the greatest member of S.")

    # 10 the proof as a procedure
    asked = [(2, False), (1.5, False), (1.25, True), (1.375, True), (1.4375, False), (1.40625, True), (1.421875, False), (1.4140625, True)]
    ans10, u10 = _bolzano(lambda c: c * c < 2, F(1), 1, 7)
    lo, hi, mids = 1.0, 2.0, []
    for _ in range(7):
        mid = (lo + hi) / 2
        mids.append(mid)
        if mid * mid < 2:
            lo = mid
        else:
            hi = mid
    a(10, all((c * c < 2) == yes for c, yes in asked) and ans10 == [0, 1, 1, 0, 1, 0, 1] and u10 == F(181, 128) == 1 + F(1, 4) + F(1, 8) + F(1, 32) + F(1, 128) and float(u10) == 1.4140625 and (2, 2 + 1, 2 + 1 + 2, 2 + 1 + 2 + 2) == (2, 3, 5, 7) and mids == [c for c, _ in asked[1:]] and (lo, hi) == (1.4140625, 1.421875) and _all([(1.25**2, "1.5625"), (1.375**2, "1.890625"), (1.4375**2, "2.0664"), (1.40625**2, "1.9775"), (1.421875**2, "2.0217"), (1.4140625**2, "1.99957"), (1 / 128, "0.0078125")]) and bin(math.isqrt(2 * 4**16))[2:] == "10110101000001001" and hi - lo == 1 / 128, says="**Answer:** (a) Yes if c² < 2, no if c² > 2. (b) The exponents are 2, 1, 2, 2. (c) 1.4140625, in the binary system 1.0110101. Each new question decides one binary digit. (d) The midpoints 1.5, 1.25, 1.375, 1.4375, 1.40625, 1.421875, 1.4140625 are the numbers of his questions. (e) The 1 must be a D, and n + n must be m + n.")

    # 11 the two halves and the weak point
    more = [1.4140625 + 1 / 256, 1.4140625 + 1 / 512, 1.4140625 + 1 / 1024]
    a(11, 1.414 < 1.4140625 and 1.414**2 < 2 and more == [1.41796875, 1.416015625, 1.4150390625] and all(c * c > 2 for c in more) and _all([(more[0] ** 2, "2.0106"), (more[1] ** 2, "2.0051"), (more[2] ** 2, "2.0023"), (1.4145**2, "2.0008"), (sq(2) + 0.001, "1.41521"), (1.4150390625 - 1.4142136, "0.00083")]) and more[2] < sq(2) + 0.001 < more[1] and sq(2) < 1.4145 < more[2], says="**Answer:** (a) 1.414 is below 1.4140625, which got a yes. (b) The no at 1.4150390625 lies below U + 0.001. (c) Only to know that the values approach a number U. Among the fractions they approach none and §12 is false. (d) Take M as \"x is not an upper bound of T\". The U of §12 is the least upper bound of T.")

    # 12 two mistakes that are mirror images
    times = [2.0, 1.5, 1.25, 1.125]
    a(12, _first_index(lambda k: 1 - 0.5**k > 0.999) == 10 and rounds_to(1 - 1 / 1024, "0.99902") and rounds_to(1 - 1 / 512, "0.99805") and times == [1 + 0.5**k for k in range(4)] and close(1.125 - 13 * 0.05, 0.475) and 1.125 - 12 * 0.05 > 0.5 and all(1 + 0.5**k > 1 for k in range(40)), says="**Answer:** (a) See the table. (b) Grows and bounded gives settles. Settles gives bounded, and it gives terms to 0. None of these can be turned round. (c) After 10 terms. (d) The premise that what always improves improves without limit. The team must show a lower bound for the gains.")

    # 13 the proof of paragraph 15 on 4x and x^3 + 1
    g13 = lambda w: w**3 + 1 - 4 * w
    u13 = _zero_between(g13, 0.0, 1.0)
    a(13, _all([(g13(0.25), "0.015625"), (g13(0.3), "-0.173"), (g13(0.26), "-0.0224"), (g13(0.255), "-0.0034"), (g13(0.254), "0.00039"), (g13(0.2541), "0.000006"), (g13(0.2542), "-0.00037"), (u13, "0.2541"), (0.0156 / 4, "0.0039"), (0.0224 / 4, "0.0056"), (0.2541**3, "0.016406"), (0.2541**3 + 1, "1.016406"), (4 * 0.2541, "1.0164")]) and g13(0.2541) > 0 > g13(0.2542) and all(g13(k / 100) > g13((k + 1) / 100) for k in range(100)) and all(close(g13(q) - g13(p), (q - p) * (q * q + p * q + p * p - 4)) and -4 <= q * q + p * q + p * p - 4 <= -1 for p, q in ((0.1, 0.7), (0, 1), (0.25, 0.26))) and g13(0.2539) > 0 and g13(0.256) < 0 and 0.26 - 0.0056 < 0.256, says="**Answer:** (a) f(0) = 0 < 1 = φ(0) and f(1) = 4 > 2 = φ(1), and both are continuous. (b) For ω < 0.25, 4ω < 1 ≤ ω³ + 1. (c) g(b) − g(a) = (b − a)(b² + ab + a² − 4) < 0, and U = 0.2541. (d) From 0.25 the inequality carries on by 0.0039. From 0.26 the opposite inequality carries back by 0.0056.")

    # 14 the remark of paragraph 16
    f14 = lambda x: x**3 + 7 * x
    p14 = lambda x: 5 * x * x + 3
    g14 = lambda x: p14(x) - f14(x)
    a(14, [f14(x) for x in range(5)] == [0, 8, 22, 48, 92] and [p14(x) for x in range(5)] == [3, 8, 23, 48, 83] and all(close(g14(x), (x - 1) ** 2 * (3 - x)) for x in (0, 0.5, 1.5, 2, 2.5, 4, -1)) and (g14(0.5), g14(1.5), g14(2), g14(3), g14(4)) == (0.625, 0.375, 1, 0, -9) and all(g14(k / 100) > 0 for k in range(0, 300) if k != 100) and all(g14(k / 100) < 0 for k in range(301, 401)), says="**Answer:** (a) f(0) = 0 < 3 and f(4) = 92 > 83. (b) Equal at 1 (both 8) and at 3 (both 48). (c) φ − f = (x − 1)²(3 − x), so exactly two places. (d) The sentence that f must become greater soon after. §12 gives only that f < φ fails somewhere, and it fails by equality. (e) Count with multiplicity, or count the changes of sign, and demand finitely many places. (f) It finds 3. It cannot find 1, unless another start puts a midpoint exactly on it.")

    # 15 paragraph 17 for x^3 - 4x + 1 at 2
    p = lambda x: x**3 - 4 * x + 1
    br = lambda w: 8 + 6 * w + w * w
    a(15, p(2) == 1 and all(close(p(2 + w) - p(2), w * br(w)) for w in (1, 0.1, -0.3, 0.0004)) and 12 + 6 + 1 + 4 == 23 and _all([(0.01 / 23, "0.000435"), (0.0004 * br(0.0004), "0.0032"), (0.01 / 15, "0.000667"), (2.0004**3, "8.004801"), (2.0004**3 - 4 * 2.0004 + 1, "1.003201")]) and (br(-1), br(1)) == (3, 15) and all(3 <= br(k / 50 - 1) <= 15 for k in range(101)) and 0.0004 * br(0.0004) < 0.01, says="**Answer:** (a) ω (8 + 6ω + ω²). (b) S = 23, so ω < 0.000435, and ω = 0.0004 changes p by 0.0032. (c) At most 15, which allows ω < 0.000667. (d) δ = min(1, D/23): a promise, a ceiling, a division.")

    # 16 paragraph 18 for the same polynomial
    roots = [_zero_between(p, -3.0, -2.0), _zero_between(p, 0.0, 1.0), _zero_between(p, 1.0, 2.0)]
    a(16, [p(x) for x in range(-3, 3)] == [-14, 1, 4, 1, -2, 1] and (2**3 + 1, 4 * 2, 1 + 1, 4 * 1) == (9, 8, 2, 4) and (2**3, 4 * 2 + 1, 3**3, 4 * 3 + 1) == (8, 9, 27, 13) and _all([(roots[0], "-2.115"), (roots[1], "0.254"), (roots[2], "1.861"), (p(1.8), "-0.368"), (p(1.9), "0.259"), (p(1.86), "-0.0051"), (p(1.861), "0.0012"), (p(-2.2), "-0.848"), (p(-2.1), "0.139"), (p(-2.115), "-0.0009"), (p(-2.114), "0.0085"), (-2.115 + 0.254 + 1.861, "0.000"), (-2.115 * 0.254 * 1.861, "-0.9997"), (p(0.254), "0.0004"), (p(0.255), "-0.0034"), (0.254**3, "0.016387")]) and abs(sum(roots)) < 1e-9 and close(roots[0] * roots[1] * roots[2], -1), says="**Answer:** (a) −14, 1, 4, 1, −2, 1. One zero in each of the stretches −3 to −2, 0 to 1 and 1 to 2. (b) φ = x³ + 1 and f = 4x, with 8 < 9 at 2 and 4 > 2 at 1. Between 0 and 1 it is the pair of Problem 13. (c) f = t³ and φ = 4t + 1, with 8 < 9 and 27 > 13. (d) The split changes at 0, so he looks at p(0) first. (e) −2.115, 0.254 and 1.861, with the sum 0 and the product −1.")

    # 17 the chain of paragraphs is answered in words
    a.words(17)

    # 18 the wrong letter
    best, worst = (lambda m: m - 1), (lambda m: m * (m - 1) // 2)
    a(18, all(m * math.log2(m) <= m * m for m in (1, 2, 10, 1000)) and (best(1000), worst(1000)) == (999, 499500) and all(0.49 * m * m <= worst(m) <= 0.5 * m * m for m in (50, 1000, 10**6)) and best(10**6) / 10**12 < 1e-5 and worst(10**6) > 1000 * 10**6 and all(m / 2 <= best(m) <= m for m in (2, 10, 10**6)), says="**Answer:** (a) Yes, with C = 1. So being O(n²) is no reason to reject anything. (b) \"Its running time is Ω(n²) in the worst case.\" (c) Best case: O(n²), O(n), Ω(n). Worst case: O(n²), Ω(n²), Θ(n²), Ω(n). For every input: O(n²) and Ω(n). (d) No. Ask whether the bound is reached.")

    # 19 witnesses
    g19 = lambda m: 3 * m * m - 100 * m + 7
    a(19, (g19(33), g19(34), g19(99), g19(100), g19(1000)) == (-26, 75, 19510, 20007, 2900007) and (2 * 99**2, 2 * 100**2) == (19602, 20000) and _first_index(lambda m: g19(m) > 0 and all(g19(q) > 0 for q in range(m, m + 300))) == 34 and _first_index(lambda m: all(g19(q) >= 2 * q * q for q in range(m, m + 2000))) == 100 and _first_index(lambda m: all(10 * g19(q) >= 29 * q * q for q in range(m, m + 3000))) == 1000 and all(g19(m) <= 3 * m * m for m in range(1, 5000)) and all(g19(m) < 3 * m * m for m in (1, 10**3, 10**9)) and close(0.1 * 999**2 - 100 * 999 + 7, -92.9) and (4 * 50 * 50 + 7) - (50 * 50 + 100 * 50) == g19(50), says="**Answer:** (a) From n = 34. (b) 2n² ≤ g(n) ≤ 3n² for n ≥ 100. (c) n₀ = 1,000. Every C below 3 is usable and 3 is not, as in §13. (d) O bounds the size of error terms of either sign, Ω bounds positive quantities from below. (e) Split the double inequality, or take the larger n₀.")

    # 20 two Omegas
    costs = [_append_cost(k) for k in range(1, 10)]
    total = lambda m: sum(_append_cost(k) for k in range(1, m + 1))
    formula = lambda m: m + 2 ** ((m - 1).bit_length()) - 1
    a(20, costs == [1, 2, 3, 1, 5, 1, 1, 1, 9] and sum(costs) == 24 and (total(100), total(1000), total(10**6)) == (227, 2023, 2048575) and all(total(m) == formula(m) and m <= total(m) < 3 * m for m in (2, 9, 100, 1000, 4097)) and (100 + 127, 1000 + 1023, 10**6 + 1048575) == (227, 2023, 2048575) and all(_append_cost(2**k + 1) == 2**k + 1 for k in range(12)) and sum(1 for k in range(1, 10**4) if _append_cost(k) == 1) > 9900 and (10**6) ** 2 / 2 == 5e11, says="**Answer:** (a) 1, 2, 3, 1, 5, 1, 1, 1, 9, with the sum 24. (b) O(n) and Ω(1) hold. O(1) and Knuth's Ω(n) fail. The Ω(n) of Hardy and Littlewood holds. (c) T(n) = n + $$2^{K+1}$$ − 1, which gives 227, 2,023 and 2,048,575. T(n) is below 3n, so the conclusion is false. (d) Bounds for all large n add up. The older Ω says that O(n) cannot be improved to o(n). (e) The night job needs T(n) = Θ(n). The sound program needs the worst single append, which is n again and again.")

    # 21 the sign that runs one way
    a(21, all(abs(1 + 3 / m) <= 1 + 3 for m in (1, 10, 10**6)) and all(m ** -0.5 > 40 / m for m in (10**4, 10**8)) and all(abs(m + 5) <= 6 * m for m in (1, 7, 10**5)) and (2 * 50) - 50 != 0 and exp(2 * ln(1000)) / 1000 > 999 and close(exp(2 * ln(1000)), 1e6, rel=1e-9) and all(exp(v) <= exp(3) for v in (-3, 0, 2.5, 3)), says="**Answer:** (a) $$\\lvert 1 + g\\rvert \\le 1 + C$$. The function 2 is not in 1 + O(1/n), and neither is $$1 + \\tfrac{1}{\\sqrt n}$$. (b) True: (i), (iii), (iv), (vi). False: (ii), (v), (vii). (c) That the left end belongs to the set at the right end, and nothing in the other direction.")

    # 22 the rivals
    lnln = lambda m: ln(ln(m))
    a(22, (math.comb(284, 2), math.comb(283, 2), 200**2) == (40186, 39903, 40000) and _first_index(lambda m: math.comb(m, 2) >= 40000) == 284 and _first_index(lambda m: ln(m) ** ln(m) > m * m, start=3) == 1619 and _all([(exp(2), "7.389"), (exp(exp(2)), "1618.2"), (lnln(1000), "1.9326"), (1000**1.9326 / 1000, "628"), (lnln(10**6), "2.63"), (ln(1619), "7.38956"), (ln(7.38956), "2.00007"), (ln(1618), "7.38895"), (ln(7.38895), "1.99999")]) and close(ln(50) ** ln(50), 50 ** lnln(50)) and 1000 ** lnln(1000) < 10**6, says="**Answer:** (a) True, with C = 1 and n₀ = 284. For n ≤ 283 the constant is larger. The sign looks like \"much less\" and says only \"at most a constant times, in the long run\". (b) n² is of the smaller order, and it is the smaller number from n = 1,619 on. (c) The two-case function is not built from arithmetic, exp and log. Trouble comes only from things that swing.")

    # 23 a function that fits no sign
    w = lambda m: lnln(m) ** cos(m)
    a(23, _all([(cos(22), "-0.99996"), (cos(44), "0.99984"), (cos(355), "-1.00000"), (cos(710), "1.00000"), (lnln(22), "1.1285"), (lnln(44), "1.3308"), (lnln(355), "1.7702"), (lnln(710), "1.8818"), (w(22), "0.8861"), (w(44), "1.3308"), (w(355), "0.5649"), (w(710), "1.8818"), (exp(3), "20.086"), (exp(4), "54.598"), (exp(20.086) / 1e8, "5.3"), (exp(54.598) / 1e23, "5.1"), (7 * pi, "21.9911"), (22 - 7 * pi, "0.0089"), (cos(0.0089), "0.99996"), (113 * pi, "354.99997")]) and close(1 / lnln(355), w(355), rel=1e-6) and abs(22 / 7 - pi) < 0.002 and abs(355 / 113 - pi) < 1e-6 and lnln(exp(exp(4))) == 4, says="**Answer:** (a) 0.8861, 1.3308, 0.5649 and 1.8818. The four n are close to whole multiples of π. (b) Not O(1), not Ω(1), not Θ of anything simple. It lies between 1/ln ln n and ln ln n. (c) Above 5.3 · 10⁸ and above 5.1 · 10²³. For every n that is the size of an input, w is between about 1/4 and 4. (d) Only when the concept comes up often.")

    # 24 the reasons for the five lines
    cage = lambda x: x / (1 + x) <= math.log1p(x) <= x and 0 <= x - math.log1p(x) <= x * x
    hs = {m: math.fsum(1 / k for k in range(1, m + 1)) for m in (1, 2, 10, 100, 1000)}
    a(24, all(cage(x) for x in (0, 0.001, 0.05, 1, 30)) and all(hs[m] <= 1 + ln(m) and 0 < hs[m] - ln(m) - gamma < 1 / m for m in hs) and all(1 / (m + 1) - ln((m + 2) / (m + 1)) > 0 for m in (1, 5, 1000)) and _all([(hs[100], "5.187378"), (ln(100), "4.605170"), (4.605170 + 0.577216, "5.182386"), (hs[100] - ln(100) - gamma, "0.004992")]) and all(abs(exp(h) - 1) <= 2 * abs(h) for h in (0.5, -0.5, 0.01, -1e-6)) and 2 * gamma * ln(100) / 100 > ln(100) ** 3 / 100**2, says="**Answer:** (a) ln(1 + x) = x + O(x²) from the cage, and $$H_n = O(\\log n)$$. (b) Multiply out, with $$H_n = O(\\log n)$$ once more. (c) $$0 < H_n - \\ln n - \\gamma < \\tfrac1n$$, so the replacement costs $$O\\left(\\tfrac{\\log n}{n^2}\\right)$$, which is absorbed. With only O(1) the error would be $$O\\left(\\tfrac{\\log n}{n}\\right)$$. (d) $$e^{A + B} = e^A e^B$$ and $$e^B = 1 + O(B)$$.")

    # 25 the print and the numbers
    h, first, last, ratio1, size = _knuth(100)
    h4, first4, last4, ratio4, size4 = _knuth(10**4)
    c6 = _knuth(10**6)
    a(25, _all([(h / 100, "0.05187378"), (ln(1.05187378), "0.0505731"), (5.187378 * 0.0505731, "0.262342"), (first, "0.262342"), (5.182386**2 / 100, "0.268571"), (last, "0.268571"), (exp(0.262342), "1.29997"), (exp(0.268571), "1.30809"), (0.262342 - 0.268571, "-0.006229"), (exp(-0.006229), "0.993790"), (ratio1, "-0.006210"), (ln(100) ** 3, "97.665"), (size, "0.0097665"), (-0.006210 / 0.0097665, "-0.636"), (ratio1 / size, "-0.636"), (ln(10**4) ** 3, "781.32"), (size4 * 1e6, "7.8132"), (ratio4 * 1e6, "-4.587"), (-0.000004587 / 0.0000078132, "-0.587"), (ratio4 / size4, "-0.587"), (c6[3] / c6[4], "-0.560"), (h**3, "139.59"), (-(h**3) / 20000, "-0.006979"), (first - last, "-0.006229"), (-0.006229 + 0.006979, "0.00075")]) and ratio1 < 0 and ratio4 < 0 and -0.64 < ratio1 / size < ratio4 / size4 < c6[3] / c6[4] < -0.5, says="**Answer:** (a) Only the missing bracket. (b) $$E_1 = 0.262342$$ and $$E_5 = 0.268571$$. The two sides are 1.29997 and 1.30809, with the ratio 0.993790. (c) −0.636 at n = 100 and −0.587 at n = 10,000. (d) To −1/2. The error is of exactly the stated order, so the O is the best possible.")
