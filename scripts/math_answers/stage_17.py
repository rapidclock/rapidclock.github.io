"""Answer checks of Stage 17, Fourier analysis."""

from __future__ import annotations

import cmath
import math

from . import close, page, rounds_to
from .stage_12 import _all
from .stage_14 import _area
from .stage_16 import _alike

S = "/math/fourier-analysis/"


# ----- 17.1 building a function from waves -----


def _choir(x, sizes):
    """The sum of size * sin(nx) over the pairs (n, size)."""
    return sum(b * math.sin(n * x) for n, b in sizes)


def _odds(count, factor=1.0):
    return [(n, factor / n) for n in range(1, 2 * count, 2)]


def _boxy(deg):
    return 0 if deg % 180 == 0 else 1 if deg % 360 < 180 else -1


@page(S + "building-a-function-from-waves/")
def _(a):
    r = math.radians
    at = lambda deg, count: _choir(r(deg), _odds(count))  # noqa: E731
    a("the problem, the heat", close(325.27**2 / 2, 230**2, rel=1e-3), says="that is also 230²")
    a("step 2, the table", _all([(at(d, n), v) for d, row in ((10, ("0.174", "0.340", "0.494", "0.918", "0.782")), (45, ("0.707", "0.943", "0.801", "0.820", "0.792")), (90, ("1.000", "0.667", "0.867", "0.760", "0.780"))) for n, v in zip((1, 2, 3, 10, 50), row, strict=True)]) and rounds_to(math.pi / 4, "0.785") and rounds_to(4 / math.pi, "1.273"), says="which is 0.785")
    volts = [230 * 4 / math.pi / n for n in (1, 3, 5, 7)]
    a("step 3, volts and shares", _all(list(zip(volts, ("293", "98", "59", "42"), strict=True))) and rounds_to(100 * volts[0] / 325.27, "90") and close(293**2 / 2, 42925, abs_=1) and close(98**2 / 2, 4802) and close(59**2 / 2, 1741, abs_=1) and close(42**2 / 2, 882) and _all([(100 * v * v / 2 / 52900, t) for v, t in zip(volts, ("81", "9", "3", "1.7"), strict=True)]), says="The first wave has 81 per cent of it, the second 9, the third 3 per cent.")
    a("step 3, distortion", rounds_to(math.sqrt(1 / (8 / math.pi**2) - 1), "0.48") and rounds_to(math.sqrt(0.19 / 0.81), "0.48"), says="√(0.19/0.81) = 0.48")
    odd2 = lambda n: sum(1 / k**2 for k in range(1, 2 * n, 2))  # noqa: E731
    a("step 4, the kettle", rounds_to(8 / math.pi**2 * odd2(10), "0.980") and rounds_to(8 / math.pi**2 * odd2(100), "0.998") and close(odd2(200000), math.pi**2 / 8, rel=1e-5) and close(sum(1 / k**2 for k in range(1, 400000)), math.pi**2 / 6, rel=1e-5), says="S = \\frac{\\pi^2}{6}")
    top = lambda n: 4 / math.pi * at(90 / n, n)  # noqa: E731
    a("step 7, the horn", _all([(top(n), v) for n, v in ((1, "1.273"), (2, "1.200"), (3, "1.188"), (5, "1.182"), (10, "1.180"), (100, "1.179"))]) and all(4 / math.pi * at(d / 20, 5) <= top(5) + 1e-9 for d in range(3601)), says="its height stays at 1.179")
    si = lambda u: _area(lambda v: math.sin(v) / v, 0, u)  # noqa: E731
    a("the formula", all(close(at(d, 7), _area(lambda t: math.sin(14 * t) / (2 * math.sin(t)), 0, r(d)), rel=1e-6) for d in (10, 77, 140)) and all(abs(at(90, n) - at(d, n)) <= 1 / (2 * n * math.sin(r(d))) for n in (1, 3, 10, 40) for d in range(1, 90)) and rounds_to(si(math.pi), "1.852") and close(3.1416 - 1.7226 + 0.51 - 0.0856 + 0.0091, 1.8525, abs_=1e-6) and rounds_to(2 / math.pi * si(math.pi), "1.179"), says="Half of it is 0.926, and times 4/π that is 1.179.")

    rest = [(n, 4 / math.pi * math.cos(r(30 * n)) / n) for n in range(1, 4001, 2)]
    box = lambda deg: (_boxy(deg + 30) + _boxy(deg - 30)) / 2  # noqa: E731
    a("example 1, the shape", all(close(_choir(r(d), rest), box(d), abs_=0.01) for d in (10, 45, 90, 120, 170, 200, 300)), says="That is exactly a box that rests.")
    a("example 1, the table", _all([(1 / n, x) for n, x in ((3, "0.333"), (5, "0.200"), (7, "0.143"), (9, "0.111"), (11, "0.091"))]) and _all([(math.cos(r(30 * n)) / n, x) for n, x in ((1, "0.866"), (5, "-0.173"), (7, "-0.124"), (11, "0.079"))]) and abs(math.cos(r(90))) < 1e-9 and abs(math.cos(r(270))) < 1e-9, says="The waves 3, 9, 15 and so on are all gone.")
    v = 230 * math.sqrt(1.5)
    a("example 1, heat and volts", rounds_to(rest[0][1], "1.103") and rounds_to(rest[0][1] ** 2 / 2, "0.608") and rounds_to(0.608 / 0.667, "0.912") and rounds_to(math.sqrt(math.pi**2 / 9 - 1), "0.31") and rounds_to(v, "282") and rounds_to(v * rest[0][1], "311") and rounds_to(10 / 3, "3.3"), says="is then 282 · 1.103 = 311 volts")
    bracket = [1 - 1 / 5, 1 - 1 / 5 + 1 / 7, 1 - 1 / 5 + 1 / 7 - 1 / 11, 1 - 1 / 5 + 1 / 7 - 1 / 11 + 1 / 13]
    a("example 1, the test", _all(list(zip(bracket, ("0.80", "0.94", "0.85", "0.93"), strict=True))) and rounds_to(math.pi / (2 * math.sqrt(3)), "0.91"), says="The bracket is 0.80, then 0.94, 0.85, 0.93")
    hills = lambda x: 2 / math.pi - 4 / math.pi * sum(math.cos(2 * k * x) / (4 * k * k - 1) for k in range(1, 3000))  # noqa: E731
    a("example 2", all(close(hills(x), abs(math.sin(x)), abs_=1e-3) for x in (0, 0.4, 1.5, 2.8, 4)) and close(-1 / 2 + 1 / 6, -1 / 3) and close(-1 / 6 + 1 / 10, -1 / 15) and rounds_to(60 / math.pi, "19.1") and rounds_to(120 / (3 * math.pi), "12.7") and rounds_to(120 / (15 * math.pi), "2.5"), says="Mean 19.1 volts, and 12.7 volts at 100 hertz.")
    a("example 3", rounds_to(4 / math.pi * (1 / 2 + 1 / 3 + 1 / 10), "1.188") and rounds_to(800 / math.pi**2 * odd2(3), "93") and rounds_to(1 / 1.188, "0.84") and rounds_to(math.pi / 4, "0.79") and rounds_to(20 * math.log10(4 / math.pi), "2") and all(4 / math.pi * at(90 / n, n) <= 4 / math.pi + 1e-9 for n in range(1, 60)), says="That is about 2 decibels.")

    f1 = lambda deg: _choir(r(deg), [(1, 1), (2, 1 / 2), (3, 1 / 3)])  # noqa: E731
    a(1, _all([(f1(30), "1.266"), (f1(60), "1.299"), (f1(90), "0.667"), (f1(120), "0.433"), (f1(270), "-0.667"), ((math.pi - r(60)) / 2, "1.047"), ((math.pi - r(120)) / 2, "0.524")]) and abs(f1(180)) < 1e-12, says="(a) 1.266, 1.299, 0.667, 0.433, 0. (b) −0.667. (c) 1.047 and 0.524 on the line. (d) ¼ and 1/9.")
    a(2, [f for f in (125, 200, 250, 375, 500, 600, 625) if f % 125 == 0] == [125, 250, 375, 500, 625] and math.gcd(300, 500, 700) == 100 and math.gcd(440, 660) == 220, says="(a) 125, 250, 375, 500, 625. (b) 100 times. (c) 220 times. (d) Never.")
    stairs = lambda x: (0.5, 1, 0.5, -0.5, -1, -0.5)[int((x % (2 * math.pi)) / (math.pi / 3))]  # noqa: E731
    slant = lambda x: 1 - (x % (2 * math.pi)) / math.pi  # noqa: E731
    peak = lambda x: abs(2 - 2 * ((x % (2 * math.pi)) / math.pi)) - 1  # noqa: E731
    hill = lambda x: math.exp(-3 * (1 - math.cos(x)))  # noqa: E731
    spots = (0.3, 0.9, 1.7, 2.6)
    odd = lambda f: all(close(f(-x), -f(x), abs_=1e-9) for x in spots)  # noqa: E731
    even = lambda f: all(close(f(-x), f(x), abs_=1e-9) for x in spots)  # noqa: E731
    half = lambda f: all(close(f(x + math.pi), -f(x), abs_=1e-9) for x in spots)  # noqa: E731
    a(3, odd(slant) and odd(stairs) and even(hill) and even(peak) and [half(f) for f in (hill, slant, stairs, peak)] == [False, False, True, True] and _area(hill, 0, 2 * math.pi) > 0.5 and all(abs(_area(f, 0, 2 * math.pi)) < 1e-3 for f in (slant, stairs, peak)), says="(a) Sines: B, C. Cosines: A, D. (b) C and D. (c) A. (d) B and C 1/n, D 1/n², A faster.")
    a(4, _all([(5 / 3, "1.67"), (5 / 5, "1.00"), (5 / 7, "0.71"), (5 / 9, "0.56"), (5 / 25, "0.20"), (5 / 49, "0.10"), (5 / 27, "0.19"), (5 / 125, "0.04"), (5 / 343, "0.015"), (5 / 21, "0.24"), (5 / 441, "0.011"), (5 / 9261, "0.0005"), (5 / 21 / 0.02, "12")]), says="(a) 1/n, 1/n², 1/n³. (b) Jump, corner, change of the bend. (c) 0.24, 0.011, 0.0005. (d) Q and R.")
    s = lambda deg: _boxy(deg)  # noqa: E731
    ladder = [s(d) + s(2 * d) / 2 + s(4 * d) / 4 for d in range(22, 360, 45)]
    a(5, rounds_to(24 / math.pi, "7.64") and rounds_to(8 / math.pi, "2.55") and ladder == [1.75, 1.25, 0.75, 0.25, -0.25, -0.75, -1.25, -1.75] and _all([(4 / math.pi / n, x) for n, x in ((1, "1.273"), (2, "0.637"), (3, "0.424"), (4, "0.318"))]) and all(close(math.sin(3 * (x + math.pi / 2)), -math.cos(3 * x), abs_=1e-9) for x in spots), says="(a) 6 + 7.64 sin x + 2.55 sin 3x. (b) (4/π)(cos x − ⅓ cos 3x). (c) 100, 300, 500 Hz. (d) 1.273, 0.637, 0.424, 0.318.")
    a(6, math.ceil(300 / 41.2) == 8 and rounds_to(8 * 41.2, "330") and rounds_to(9 * 41.2, "371") and rounds_to(10 * 41.2, "412") and math.ceil(300 / 110) == 3 and 3400 // 110 == 30 and math.gcd(180, 240, 300) == 60, says="(a) From the eighth on. (b) 41.2 Hz; the sum still repeats 41.2 times a second. (c) The 3rd to the 30th. (d) 180, 240, 300 Hz and so on.")
    a(7, _all([(1200 / 343, "3.50"), (343 / 1.2, "286"), (2400 / 343, "7.00"), (343 / 2.4, "143"), (3 * 343 / 2.4, "429"), (5 * 343 / 2.4, "715")]), says="(a) 3.50 ms, 286 times. (b) It is upside down; 143 times. (c) Only odd multiples: 143, 429, 715 Hz. (d) By 2 and by 3.")
    two = lambda n: math.cos(r(12 * n)) + math.cos(r(48 * n))  # noqa: E731
    a(8, abs(two(3)) < 1e-9 and abs(two(5)) < 1e-9 and rounds_to(two(1), "1.647") and rounds_to(100 * two(7) / 7 / two(1), "8.8") and rounds_to(-100 * two(11) / 11 / two(1), "9.1") and rounds_to((36 + 4 * 42) / 90, "2.27") and rounds_to((4 / math.pi * two(1)) ** 2 / 2, "2.20") and rounds_to((4 / math.pi * two(1)) ** 2 / 2 / ((36 + 4 * 42) / 90), "0.97"), says="(a), (b) See above. (c) 8.8 and 9.1 per cent. (d) See the figure. (e) 97 per cent.")
    wires = lambda x, n: sum(math.sin(n * (x - r(120 * k))) for k in range(3))  # noqa: E731
    a(9, all(abs(wires(x, 1)) < 1e-9 and abs(wires(x, 5)) < 1e-9 and close(wires(x, 3), 3 * math.sin(3 * x), abs_=1e-9) and close(wires(x, 6), 3 * math.sin(6 * x), abs_=1e-9) for x in spots) and rounds_to(math.hypot(40, 24), "46.6") and rounds_to(72 / math.hypot(40, 24), "1.54") and rounds_to(72**2 / 2176, "2.4"), says="(a) They are the same. (b) 72 A. (c) 46.6 against 72, so 2.4 times the heat. (d) n = 3, 6, 9 and so on. (e) No fuse sits in the neutral.")
    wheel = math.pi * 0.92
    a(10, rounds_to(wheel, "2.89") and rounds_to(25 / wheel, "8.65") and rounds_to(25 / 0.6, "41.7") and rounds_to(50 / 0.6, "83.3") and rounds_to(wheel / 0.6, "4.82") and rounds_to(5 * 25 / wheel, "43.2") and sum(1 for k in range(1, 20) if k * 25 / wheel < 100) == 11, says="(a) Multiples of 8.65 Hz. (b) 41.7 and 83.3 Hz. (c) Sharp knock, soft swing. (d) Something with its own motor; it does not move with the speed. (e) At none.")
    tent = lambda x: math.pi / 4 * (math.pi / 2 - x)  # noqa: E731
    a(11, all(close(sum(math.cos(n * x) / n**2 for n in range(1, 20001, 2)), tent(x), abs_=1e-4) for x in (0, 0.5, 2, 3)) and close(_area(lambda x: tent(x) ** 2, 0, math.pi) / math.pi, math.pi**4 / 192, rel=1e-6) and rounds_to(math.pi**4 / 96, "1.0147") and rounds_to(math.pi**4 / 90, "1.0823") and rounds_to(1 + 1 / 16 + 1 / 81 + 1 / 256, "1.0788") and all(0 <= at(d, n) <= 1 for n in range(1, 30) for d in range(3, 181, 3)), says="(a) See above. (b) π²/8. (c) The horn is narrow and not high, so it has no area in the end. (d) π⁴/96 and π⁴/90.")
    soft = lambda n: [(k, 4 / math.pi * (1 - k / (2 * n)) / k) for k in range(1, 2 * n, 2)]  # noqa: E731
    slope = lambda n, x: sum((1 - k / (2 * n)) * math.cos(k * x) for k in range(1, 2 * n, 2))  # noqa: E731
    a(12, rounds_to(_choir(r(30), soft(3)), "0.764") and rounds_to(_choir(r(90), soft(3)), "0.891") and all(close(slope(n, x), math.sin(n * x) ** 2 * math.cos(x) / (2 * n * math.sin(x) ** 2), abs_=1e-9) for n in (1, 2, 3, 8) for x in spots) and close(slope(5, 0), 2.5) and all(_choir(r(90), soft(n)) < 1 for n in range(1, 60)), says="(a) 0.764 and 0.891. (b) No horns. (c) Half the slope. (d) Soft edges against ghosts.")
    cot = lambda deg: 2 / math.pi * math.log(1 / math.tan(r(deg / 2)))  # noqa: E731
    waves = lambda deg: 4 / math.pi * sum(math.cos(n * r(deg)) / n for n in range(1, 40001, 2))  # noqa: E731
    crest = max(abs(sum(math.cos(k * 2 * math.pi * i / 2000 + math.pi * k * k / 100) for k in range(1, 101))) for i in range(2000))
    a(13, all(close(cot(d), waves(d), abs_=1e-3) for d in (10, 45, 90, 150)) and abs(cot(90)) < 1e-12 and rounds_to(cot(45), "0.561") and rounds_to(cot(10), "1.551") and rounds_to(math.sqrt(50), "7.1") and crest < 12, says="(a) 1; no limit at 0. (b) See above. (c) 0, 0.561, 1.551. (d) 100 against 7.1.")

    off = lambda t, n: abs(2 * _choir(t, [(k, 1 / k) for k in range(1, n + 1)]) - (math.pi - t)) / math.sqrt(2)  # noqa: E731
    apart = lambda n: max(min(t, off(t, n)) for t in [k * 0.0005 for k in range(1, 1600)])  # noqa: E731
    a("the paper", rounds_to(2 * si(math.pi), "3.704") and rounds_to(4 * si(math.pi), "7.41") and rounds_to(2 * math.pi, "6.28") and rounds_to(2**0.25, "1.19") and rounds_to(math.sqrt(2) / 0.01, "141") and rounds_to(apart(100), "0.111") and rounds_to(apart(140), "0.093") and rounds_to(2 * si(math.pi) - math.pi, "0.56"), says="finds 0.111 for 100 waves, and 0.093 for 140")


# ----- 17.2 finding the coefficients -----


def _part(values, n):
    """a and b of the wave with n swings in evenly spaced readings."""
    turn = [2 * math.pi * n * k / len(values) for k in range(len(values))]
    return tuple(2 * sum(v * g(t) for v, t in zip(values, turn, strict=True)) / len(values) for g in (math.cos, math.sin))


def _coef(f, n, start=0.0, stop=2 * math.pi, steps=4000):
    """a_n and b_n of f by the formulas of Step 4, on the period from start to stop. Midpoints, so jumps do no harm."""
    long, h = stop - start, (stop - start) / steps
    places = [start + (k + 0.5) * h for k in range(steps)]
    return tuple(2 * sum(f(x) * g(2 * math.pi * n * x / long) for x in places) / steps for g in (math.cos, math.sin))


def _seen(n, half=45):
    """The factor of a groove whose contacts lie `half` degrees beside the lowest point."""
    return 1 + (-1) ** n * math.cos(math.radians(n * half)) / math.cos(math.radians(half))


@page(S + "finding-the-coefficients/")
def _(a):
    r = math.radians
    shaft = [63, 43, -31, -39, 8, -1, -49, -29, 40, 45, -1, 11]
    parts = [_part(shaft, n) for n in range(6)]
    sizes = [math.hypot(*p) for p in parts]
    test = [1, 0, -1, 0] * 3
    a("step 2, by hand", [x * t for x, t in zip(shaft, test, strict=True)] == [63, 0, 31, 0, 8, 0, 49, 0, 40, 0, 1, 0] and sum(x * t for x, t in zip(shaft, test, strict=True)) == 192 and 43 + 39 - 1 + 29 + 45 - 11 == 144 and 192 / 12 == 16 and 144 / 12 == 12 and math.hypot(32, 24) == 40, says="The sum of the products is 192, so the mean is 16.")
    a("step 2, the table", _all([(parts[1][0], "24.1"), (parts[1][1], "-17.9"), (parts[2][0], "2.0"), (parts[2][1], "0.9"), (parts[3][0], "32.0"), (parts[3][1], "24.0"), (parts[4][1], "0.3"), (parts[5][0], "-0.1"), (parts[5][1], "-0.1"), (sizes[1], "30"), (sizes[2], "2"), (sizes[3], "40"), (sizes[4], "0"), (sizes[5], "0")]) and abs(parts[4][0]) < 0.05, says="It has three lobes, and nothing else.")
    wide = [shaft[k] + shaft[k + 6] - 10 for k in range(6)]
    a("step 1, the caliper", all(abs(w) < 5 for w in wide) and close(40 + 2 * 0.04, 40.08), says="The circle that fits around them has a diameter of 40.08")
    grid = [k * math.pi / 500 for k in range(1000)]
    mean = lambda f: sum(f(x) for x in grid) / 1000  # noqa: E731
    a("step 3, the means", all(close(mean(lambda x, m=m, n=n, g=g, h=h: g(m * x) * h(n * x)), 0.5 if m == n and g is h else 0, abs_=1e-9) for m in range(1, 6) for n in range(1, 6) for g, h in ((math.cos, math.cos), (math.sin, math.sin), (math.sin, math.cos))), says="We get half of what we want, so we take it twice.")
    square = lambda x: _boxy(math.degrees(x))  # noqa: E731
    a("step 4, the square wave", all(close(_coef(square, n)[1], 4 / math.pi / n if n % 2 else 0, abs_=1e-4) and abs(_coef(square, n)[0]) < 1e-9 for n in range(1, 8)), says="One line, and nothing has fallen from the sky.")
    block = lambda d: lambda x: 1.0 if abs(x) < math.pi * d else 0.0  # noqa: E731
    a("step 5, the block", all(close(_coef(block(d), n, -math.pi, math.pi, 6000)[0], 2 * math.sin(n * math.pi * d) / (n * math.pi), abs_=1e-3) for d in (0.2, 1 / 3, 0.5) for n in range(1, 8)) and all(abs(math.sin(n * math.pi / 3)) < 1e-9 for n in (3, 6, 9)), says="A block that is on for a third of the time has no third wave, no sixth, no ninth.")
    heat = sum(x * x for x in shaft) / 12
    a("step 7, the heats", rounds_to(heat, "1279.5") and _all([((parts[0][0] / 2) ** 2, "25"), (sizes[1] ** 2 / 2, "452.1"), (sizes[2] ** 2 / 2, "2.4"), (sizes[3] ** 2 / 2, "800.0")]) and close(25 + 452.1 + 2.4 + 800, 1279.5), says="That makes 1,279.5. There is no room for anything else.")
    left = lambda c: sum((v - c * t) ** 2 for v, t in zip(shaft, test, strict=True)) / 12  # noqa: E731
    a("step 7, the best number", min(range(100), key=left) == 32 and all(close(left(c), heat - 32**2 / 2 + (c - 32) ** 2 / 2) for c in (0, 10, 50)), says="The number that we found by taking a mean is also the best number that there is.")
    saw = lambda x: (math.pi - x % (2 * math.pi)) / 2  # noqa: E731
    a("the saw", close(_coef(lambda x: saw(x) ** 2, 0)[0] / 2, math.pi**2 / 12, abs_=1e-5) and close(sum(1 / n**2 for n in range(1, 200000)) / 2, math.pi**2 / 12, rel=1e-5), says="That is the same number.")
    two = [saw(x - 0.9) - saw(x - 2.7) for x in (1, 2, 2.6)] + [saw(x - 0.9) - saw(x - 2.7) for x in (0.1, 3, 5, 6)]
    a("a block is two saws", all(close(v, two[0]) for v in two[:3]) and all(close(v, two[3]) for v in two[3:]) and close(two[0] - two[3], math.pi), says="A block is two saws.")

    lake = [16 / (n * math.pi) ** 2 for n in (1, 3, 5)]
    speed = math.sqrt(9.81 * 19)
    a("example 1, the waves", _all([(lake[0], "1.621"), (lake[1], "0.180"), (lake[2], "0.065"), (1.621**2 / 2, "1.314"), (100 * 1.314 / (4 / 3), "98.6"), (9600 / math.pi**4, "98.6"), (speed, "13.65")]) and all(close(2 * _area(lambda x, n=n: 2 * (1 - 2 * x) * math.cos(n * math.pi * x), 0, 1), 8 * (1 - math.cos(n * math.pi)) / (n * math.pi) ** 2, abs_=1e-6) for n in range(1, 6)), says="That is 98.6 per cent.")
    first = 776000 / speed
    level = lambda hours: sum(16 / (n * math.pi) ** 2 * math.cos(2 * math.pi * n * hours * 3600 / first) for n in range(1, 4001, 2))  # noqa: E731
    a("example 1, the harbour", rounds_to(first / 100, "568") and _all([(first / 3600, "15.8"), (first / 3 / 3600, "5.3"), (first / 5 / 3600, "3.2"), (first / 7200, "7.9")]) and all(close(level(t), 2 - 4 * t / 7.894, abs_=2e-3) for t in (0, 1, 3, 5, 7)) and close(level(7.894), -2, abs_=2e-3) and rounds_to(4 / 7.9, "0.5"), says="The level falls evenly from +2 to −2 metres while ωt goes from 0 to π, in 7.9 hours.")
    a("example 2, the table", _all([(_seen(n), v) for n, v in ((2, "1"), (3, "2"), (4, "-0.41"), (5, "2"), (6, "1"), (8, "2.41"))]) and all(abs(_seen(n)) < 1e-9 for n in (1, 7, 9)) and all(close(_seen(n), 1 + (-1) ** n * math.sqrt(2) * math.cos(r(45 * n))) for n in range(1, 10)), says="F is 0 for n = 1, 7 and 9.")
    a("example 2, another groove", all(abs(_seen(n, 60)) < 1e-9 for n in (1, 2, 4, 5, 7, 8, 10)) and all(close(_seen(n, 60), 3) for n in (3, 6, 9)) and close(abs(_seen(7, 30)), 2, abs_=0.01) and abs(_seen(6, 30)) < 0.2 and 2 * 40 == 80, says="With 60° between the walls (here it is 90°), F is 3 for three, six and nine lobes, but 0 for all other numbers up to ten.")
    traffic = lambda first_day, days: [900 if (first_day + t) % 7 < 5 else 550 for t in range(days)]  # noqa: E731

    def swing(values):
        turn = [2 * math.pi * t / 7 for t in range(len(values))]
        return 2 * abs(sum(v * cmath.exp(1j * t) for v, t in zip(values, turn, strict=True))) / len(values)

    calm = lambda v: [x - sum(v) / len(v) for x in v]  # noqa: E731
    a("example 3", _all([(swing(traffic(2, 31)), "265"), (swing(traffic(4, 31)), "103"), (swing([800] * 31), "116"), (swing(traffic(2, 28)), "180"), (swing(traffic(4, 28)), "180"), (swing(calm(traffic(2, 31))), "171"), (swing(calm(traffic(4, 31))), "189"), (1 + 2 * math.cos(2 * math.pi / 7), "2.25"), (2 * 800 * 2.25 / 31, "116"), (2 / 7 * 350 * 2 * math.cos(math.pi / 7), "180")]) and (5 * 900 + 2 * 550) / 7 == 800, says="Then the result is 180 in both years.")

    f1 = lambda x: 5 + 3 * math.cos(x) - 2 * math.sin(4 * x)  # noqa: E731
    near = lambda p, q: all(close(u, v, abs_=1e-9) for u, v in zip(p, q, strict=True))  # noqa: E731
    a(1, near(_coef(f1, 0), (10, 0)) and near(_coef(f1, 1), (3, 0)) and near(_coef(f1, 2), (0, 0)) and near(_coef(f1, 4), (0, -2)) and near(_coef(lambda x: math.cos(x) ** 2, 2), (0.5, 0)) and all(close(math.sin(x) * math.cos(3 * x), (math.sin(4 * x) - math.sin(2 * x)) / 2) and close(math.sin(x) ** 3, 0.75 * math.sin(x) - 0.25 * math.sin(3 * x)) for x in (0.4, 1.1, 2.5)) and close(mean(lambda x: (2 + 3 * math.cos(x) - 4 * math.sin(2 * x)) ** 2), 16.5), says="(a) 10, 3, 0, −2. (b) ½ + ½ cos 2x. (c) ½ sin 4x − ½ sin 2x. (d) ¾ sin x − ¼ sin 3x. (e) 16.5.")
    a(2, all(close(_coef(lambda x: x, n, -math.pi, math.pi, 8000)[1], -2 * math.cos(n * math.pi) / n, abs_=1e-3) for n in range(1, 6)) and close(_coef(lambda x: x * x, 0, -math.pi, math.pi)[0] / 2, math.pi**2 / 3, abs_=1e-4), says="(a) A saw, only sines. (b) −2 cos(nπ)/n. (c) π/2. (d) 0; the sum is π²/6.")
    pump = [10 * math.sin(0.2 * n * math.pi) / (n * math.pi) for n in range(1, 10)]
    a(3, _all(list(zip(pump[:4], ("1.87", "1.51", "1.01", "0.47"), strict=True))) and abs(pump[4]) < 1e-9 and all(v < 0 for v in pump[5:]) and _all([(1.87**2 / 2 / 5 * 100, "35"), (1.51**2 / 2 / 5 * 100, "23"), (1.87**2 / 2, "1.75"), (1.51**2 / 2, "1.14"), (1 + 1.87 + 1.51 + 1.01 + 0.47, "5.86")]), says="(a) 1 litre a second. (b) 1.87, 1.51, 1.01, 0.47, 0. (c) n = 5. (d) 20, 35 and 23 per cent. (e) 30 minutes.")
    rest = [1, -13, -9, 0, -7, -8, 9, 23, 14, 0, 9, 14]
    almanac = [(80, 12, 15), (111, 14, 21), (141, 16, 4), (172, 16, 50), (202, 16, 5), (233, 14, 20), (264, 12, 16), (294, 10, 15), (325, 8, 26), (355, 7, 39), (21, 8, 29), (52, 10, 21)]
    third, one = _part(rest, 3), _part(rest, 1)
    small = [v - 2.75 - sum(_part(rest, n)[0] * math.cos(n * k * math.pi / 6) + _part(rest, n)[1] * math.sin(n * k * math.pi / 6) for n in (1, 3)) for k, v in enumerate(rest)]
    a(4, [round(60 * (h + m / 60 - 12.24 - 4.59 * math.sin(2 * math.pi * (d - 80) / 365))) for d, h, m in almanac] == rest and sum(rest) == 33 and _all([(33 / 12, "2.75"), (third[0], "-0.2"), (third[1], "-9.7"), (one[1], "-10.5"), (0.866 * -39, "-33.8"), (4.59 - 10.5 / 60, "4.42"), (math.sqrt(sum(v * v for v in small) / 12), "2")]) and 1 + 9 - 7 - 9 + 14 - 9 == -1 and -13 - 8 - 23 - 14 == -58 and -9 - 7 - 14 - 9 == -39, says="(a) 2.75. (b) −9.7 sin 3θ. (c) −10.5. (d) A maximum is not a coefficient. (e) The second half of the year is nearly the first half upside down.")
    hill = lambda x: x * (math.pi - x) if x >= 0 else x * (math.pi + x)  # noqa: E731
    twin = lambda x: abs(x) * (math.pi - abs(x))  # noqa: E731
    a(5, all(close(_coef(hill, n, -math.pi, math.pi)[1], 4 * (1 - math.cos(n * math.pi)) / (math.pi * n**3), abs_=1e-4) and close(_coef(twin, n, -math.pi, math.pi)[0], -2 * (1 + math.cos(n * math.pi)) / n**2, abs_=1e-4) for n in range(1, 7)) and close(_coef(twin, 0, -math.pi, math.pi)[0], math.pi**2 / 3, abs_=1e-4) and close(sum((-1) ** k / (2 * k + 1) ** 3 for k in range(1000)), math.pi**3 / 32) and rounds_to(math.pi**3 / 32, "0.969") and rounds_to(1 - 0.0370 + 0.0080 - 0.0029, "0.968"), says="(a) 8/(πn³) for odd n. (b) π³/32. (c) a₀ = π²/3, and −4/n² for even n. (d) The sum of 1/n² is π²/6. (e) Corner against change of bend.")
    over = lambda f, ms, begin=0.0: sum(math.sin(2 * math.pi * f * t + begin) * math.sin(2 * math.pi * 1000 * t) for t in [(k + 0.5) * ms / 4e7 for k in range(40000)]) / 40000  # noqa: E731
    sun = lambda ms: 2 * (1 - math.cos(2 * math.pi * ms)) / (2 * math.pi * ms)  # noqa: E731
    a(6, abs(sun(10)) < 1e-9 and abs(over(100, 10)) < 1e-9 and close(0.002 * over(1000, 10), 0.001) and _all([(sun(10.25), "0.031"), (sun(10.25) / 0.001, "31"), (1 / math.pi, "0.318")]) and abs(over(1050, 10, 1.2)) > 0.1 and abs(over(1050, 20, 1.2)) < 1e-9, says="(a) 0, 0 and 0.001 volts. (b) 0. (c) 0.031 volts; the door closes on the hand. (d) Count blinks, not milliseconds. (e) No, 20 milliseconds.")
    dial = [-3.5, -13.4, -12.5, -3.9, 3.0, 2.0, -4.0, -6.1, 0.5, 11.4, 16.5, 10.0]
    d1, d2 = _part(dial, 1), _part(dial, 2)
    zero = [(math.degrees(math.atan2(-3.75, 9.09)) + 180 * k) / 2 for k in range(1, 5)]
    a(7, _all([(d1[0], "0.2"), (d1[1], "-7.65"), (d2[0], "-3.75"), (d2[1], "-9.09"), (math.hypot(*d1), "7.65"), (math.hypot(3.75, 9.09), "9.83"), (sum(v * v for v in dial) / 12, "77.7"), (7.65**2 / 2, "29.3"), (9.83**2 / 2, "48.3"), (458 * 0.0167, "7.65"), (229 * 0.0429, "9.82"), (math.tan(r(11.7)) ** 2, "0.0429"), (458 * 0.0934, "42.8"), (229 * 0.04996, "11.4"), (math.tan(r(12.6)) ** 2, "0.04996")]) and _all(list(zip(zero, ("78.8", "168.8", "258.8", "348.8"), strict=True))) and _all([(z / 360 * 365.25, v) for z, v in zip(zero, ("80", "171", "263", "354"), strict=True)]), says="(a) It fits. (b) 7.65 and 9.83 minutes, and next to nothing else. (c) n = 1 the oval way, n = 2 the tilt. (d) Yes. (e) 43 minutes once a year, 11 twice.")
    push = lambda n: 2 * math.sin(0.2 * n * math.pi) / (n * math.pi)  # noqa: E731
    gain = lambda f: 1 / math.sqrt((1 - (f / 40) ** 2) ** 2 + (f / 40 / 25) ** 2)  # noqa: E731
    a(8, _all([(push(1), "0.374"), (push(2), "0.303"), (gain(20), "1.33"), (gain(40), "25"), (push(1) * gain(20), "0.50"), (push(2) * gain(40), "7.6"), (gain(70 / 3), "1.51"), (gain(140 / 3), "2.75"), (push(1) * gain(70 / 3), "0.57"), (push(2) * gain(140 / 3), "0.83"), (7.6 / 0.83, "9"), (push(1) * 25, "9.4")]) and [1200 / n for n in (1, 2, 3, 4, 5)] == [1200, 600, 400, 300, 240] and abs(push(5)) < 1e-9, says="(a) The second wave of the push has 40 hertz. (b) 0.50 and 7.6. (c) 0.57 and 0.83. (d) 1,200, 600, 400, 300.")
    pulse = lambda x: math.cos(3 * (x - math.pi / 2)) if abs(x - math.pi / 2) < math.pi / 6 else -math.cos(3 * (x - 1.5 * math.pi)) if abs(x - 1.5 * math.pi) < math.pi / 6 else 0.0  # noqa: E731
    top = 60 / 67.2
    a(9, rounds_to(_coef(pulse, 1)[1], "0.4135") and rounds_to(0.6366 * 0.6495, "0.4135") and _all([(325 / 2 * 0.4135, "67.2"), (top, "0.893"), (top**2 / 6, "0.133"), (120 / 325, "0.369"), ((120 / 325) ** 2 / 2, "0.068"), (top**2 / 6 / ((120 / 325) ** 2 / 2), "1.95"), (math.sqrt(1.95), "1.4"), ((0.4135 * 0.893) ** 2 / 2, "0.068")]) and close(_coef(lambda x: pulse(x) ** 2, 0)[0] / 2, 1 / 6, abs_=1e-3), says="(a) Only n = 1. (b) 0.4135 I₀. (c) 0.893 A. (d) 0.133 against 0.068. (e) Choose wires for 1.4 times the current.")
    row = [math.sqrt(1 / 12 - 1 / math.pi**2 / 2), math.sqrt(1 / 3 - 2 / math.pi**2 * 1.25), math.sqrt(1 / 12 - 8 / math.pi**4)]
    a(10, _all(list(zip(row, ("0.18", "0.28", "0.035"), strict=True))) and _all([(4 / math.pi**2, "0.405"), (0.3333 - 0.2026 - 0.0507, "0.0800"), (row[0] / row[2], "5"), (row[1] / row[2], "8"), (2 / math.pi, "0.637"), (2 / (3 * math.pi), "0.212"), (2 / (5 * math.pi), "0.127")]) and all(close(2 * _area(lambda x, n=n: math.cos(n * math.pi * x), 0.5, 1), -2 / (n * math.pi) * math.sin(n * math.pi / 2), abs_=1e-6) for n in range(1, 6)), says="(a) 0.18. (b) 0.28. (c) 0.035. (d) Dark edges. (e) Like 1/n; ghosts beside the letter. This is why JPEG photos are stored in cosines, and why text looks bad in them.")
    space = lambda c: mean(lambda t: (20 + c * math.cos(3 * t)) * (20 - 8 * c * math.cos(3 * t))) * math.pi  # noqa: E731
    a(11, close(space(0.04), 400 * math.pi - 4 * math.pi * 0.04**2) and rounds_to(400 * math.pi, "1256.64") and rounds_to(4 * math.pi * 0.04**2, "0.02") and rounds_to(4 * 0.04**2 / 400 * 1e6, "16") and rounds_to(40 * math.pi, "125.66") and 20 / 8 == 2.5, says="(b) πw; nothing. (c) 0.02 mm² less. (d) 2.5 mm. (e) The circle is the largest.")
    a(12, close(saw(1e-12), math.pi / 2) and close(saw(-1e-12), -math.pi / 2) and all(close(square(x), 2 / math.pi * (saw(x) - saw(x - math.pi)), abs_=1e-9) for x in (0.5, 2, 4, 6)), says="The sum is f(x) at every place without a jump, and the middle at a jump.")
    look = lambda n, count: [round(math.cos(2 * math.pi * n * k / count), 9) + 0.0 for k in range(count)]  # noqa: E731
    a(13, [n for n in range(28) if look(n, 12) == look(3, 12)] == [3, 9, 15, 21, 27] and look(15, 13) == look(2, 13) and all(look(n, 41) != look(m, 41) for n in range(21) for m in range(n)) and look(20, 40) != look(19, 40) and all(abs(math.sin(2 * math.pi * 20 * k / 40)) < 1e-9 for k in range(40)), says="(a) Three lobes. (b) 9, 15, 21, 27, … (c) Up to n = 5, if nothing faster is there. (d) The same readings no, 13 yes. (e) 41.")

    a("the paper, counting along", _all([(math.log(0.1) / math.log(0.9), "22"), (math.log(0.1) / math.log(1 - 0.1 / 9), "206"), (math.log(0.1) / math.log(0.999), "2301")]), says="For j = 3 one needs 206 steps, and for j = 10 it takes 2,301.")
    share = lambda p: 5 ** (-2 * p) / (3 ** (-2 * p) + 5 ** (-2 * p))  # noqa: E731
    a("the paper, two waves at eight points", look(3, 8) == look(5, 8) and share(0) == 0.5 and _all([(share(1), "0.265"), (1 - share(1), "0.735"), (share(2), "0.115"), (1 - share(2), "0.885"), (200 * share(1) ** 2, "14"), (200 * share(2) ** 2, "2.6"), (200 * share(0) ** 2, "50")]), says="At the eight points everything is perfect, and in between half of the heat is wrong.")

    def little(p, steps):
        power = [0] + [j ** (-2 * p) for j in range(1, 65)]
        power = [v / sum(power) for v in power]
        at = wrong = heat = 0.0
        for k in range(1, 16):
            same = [j for j in range(1, 65) if j % 32 in (k, 32 - k)]
            whole = sum(power[j] for j in same)
            missing = math.exp(-whole * steps / 2)
            heat += 1 / k**2
            at += missing**2 / k**2
            wrong += sum((power[j] / whole * (1 - missing) - (j == k)) ** 2 for j in same) / k**2
        return at / heat, wrong / heat

    grid_p = (0, 0.5, 1, 1.5, 2)
    a("the paper, the little sum", _all([(little(p, 1000)[1], v) for p, v in zip(grid_p, ("0.7500", "0.0374", "0.0066", "0.0220", "0.0634"), strict=True)]) and _all([(little(1.5, 1000)[0], "0.0191"), (little(2, 1000)[0], "0.0631")]) and min(grid_p, key=lambda p: little(p, 1000)[1]) == 1 and min(grid_p, key=lambda p: little(p, 10000)[1]) == 1.5, says="its best p moves from 1 to 1.5")
    a("the paper, decibels", _all([(10 ** ((25.57 - 19.32) / 10), "4.2"), (10 ** ((30.47 - 18.40) / 10), "16"), (100 * (1 - 10**-0.02), "5")]), says="So the error becomes 4.2 times smaller, and for text 16 times.")
    groove = lambda n, v: abs(_seen(n, 90 - v / 2))  # noqa: E731
    a("the code", rounds_to(min(groove(n, 41) for n in range(2, 11)), "1.16") and rounds_to(min(max(groove(n, 43), groove(n, 150)) for n in range(2, 11)), "1.52") and min(max(groove(n, 90), groove(n, 120), 1 + (-1) ** n) for n in range(2, 11)) > 0.999, says="A groove of 41° multiplies every number of lobes from 2 to 10 by at least 1.16.")


# ----- 17.3 the complex form -----


def _arrows(f, n, steps=4000):
    """c_n of a function of the angle, by midpoints."""
    h = 2 * math.pi / steps
    return sum(f((k + 0.5) * h) * cmath.exp(-1j * n * (k + 0.5) * h) for k in range(steps)) / steps


def _pair(a, b, c, d):
    """The two arrows of (a cos + b sin) + i(c cos + d sin)."""
    return complex(a + d, c - b) / 2, complex(a - d, c + b) / 2


def _axes(p, q):
    """Long and short half axis, direction of the long one and the moment, in degrees."""
    a, b = math.degrees(cmath.phase(p)), math.degrees(cmath.phase(q))
    return abs(p) + abs(q), abs(abs(p) - abs(q)), (a + b) / 2, (b - a) / 2


def _chain(code):
    """Time and change of direction at each step of a chain code, and the length of the walk."""
    steps = [(math.sqrt(2) if d % 2 else 1.0, cmath.exp(1j * math.pi * d / 4)) for d in map(int, code)]
    t, out = 0.0, []
    for k, (long, way) in enumerate(steps):
        out.append((t, way - steps[k - 1][1]))
        t += long
    return out, t


def _coded(code, n):
    """c_n of a chain code from its corners."""
    found, total = _chain(code)
    return -total / (4 * math.pi**2 * n * n) * sum(j * cmath.exp(-2j * math.pi * n * t / total) for t, j in found)


@page(S + "the-complex-form/")
def _(a):
    r = math.radians
    turn = lambda deg: cmath.exp(1j * math.radians(deg))  # noqa: E731
    near = lambda z, w, e=1e-9: abs(z - w) < e  # noqa: E731
    pull = lambda s, m=0.3: 2 * m * s / (s * s + m * m)  # noqa: E731
    a("step 2, the pulls", _all([(pull(1), "0.55"), (pull(0.9), "0.60"), (pull(1.1), "0.51"), (pull(0.3), "1.00"), (pull(1.7), "0.34"), (pull(0.9) - pull(1.1), "0.09"), (pull(0.3) - pull(1.7), "0.66")]) and max(range(1, 200), key=lambda k: pull(k / 100)) == 30, says="At rest both pull equally, and the fan hums and stays.")
    a("step 3, two coils", all(near(math.cos(r(t)) + 1j * math.cos(r(t - 90)), turn(t)) for t in range(0, 360, 20)), says="The sum of two swings is one arrow of constant length that turns, and there is no second one.")
    shaft = [63, 43, -31, -39, 8, -1, -49, -29, 40, 45, -1, 11]
    c = {n: sum(v * turn(-30 * n * k) for k, v in enumerate(shaft)) / 12 for n in range(-5, 7)}
    a("steps 4 and 5, the shaft", near(12 * c[3], 192 - 144j, 1e-9) and close(abs(c[3]), 20) and rounds_to(math.degrees(cmath.phase(c[3])), "-36.9") and rounds_to(36.87 / 3, "12.3") and all(near(c[-n], c[n].conjugate()) for n in range(1, 6)) and rounds_to(abs(c[1]), "15") and near(63 - 43j + 31 - 39j + 8, sum(v * (-1j) ** k for k, v in enumerate(shaft[:5]))), says="Its length is")
    a("step 5, Parseval", close(sum(abs(z) ** 2 for z in c.values()), sum(v * v for v in shaft) / 12), says="Every arrow counts with the square of its length, and that is all.")
    a("step 5, the block", all(near(_arrows(lambda x, d=d: 1.0 if min(x, 2 * math.pi - x) < math.pi * d else 0.0, n), math.sin(n * math.pi * d) / (n * math.pi), 1e-3) for d in (0.2, 0.5) for n in (1, 2, 3, -4)), says="takes one line")
    a("step 6, the store", all(near(h, w, 0.006) for h, w in ((1 / (1 + 1j), 0.71 * turn(-45)), (1 / (1 + 2j), 0.45 * turn(-63.4)), (1 / (1 + 5j), 0.2 * turn(-78.7)))), says="A differential equation has become a division.")
    p, q = 1.9 * turn(10), 0.8 * turn(50)
    points = [(abs(p * turn(t) + q * turn(-t)), t, p * turn(t) + q * turn(-t)) for t in range(360)]
    far = max(points, key=lambda v: round(v[0], 9))
    a("step 7 and the proof, the ellipse", close(far[0], 2.7) and far[1] == 20 and near(far[2], 2.7 * turn(30)) and close(min(points)[0], 1.1), says="That is an ellipse with the half axes p + q and p − q")

    flow, w = 75 / (0.8 / 3), 2 * math.pi / 0.8
    size = {n: 2 * flow * math.sin(r(60 * n)) / (n * math.pi) for n in (1, 2, 3)}
    a("example 1, the table", _all([(flow, "281"), (75 / 0.8, "93.75"), (size[1], "155"), (size[2], "77.5"), (w, "7.85"), (w * 1.5, "11.8"), (abs(1 + 2j * w * 1.5), "23.6"), (abs(1 + 3j * w * 1.5), "35.4"), (155 / 11.8, "13.1"), (77.5 / 23.6, "3.3"), (155 / 5.97, "26"), (abs(1 + 1j * w * 0.75), "5.97")]) and abs(size[3]) < 1e-9 and rounds_to(math.degrees(cmath.phase(1 / (1 + 1j * w * 1.5))), "-85") and close(93.75 / 13.1, 7, rel=0.03), says="A flow that swings by more than its own mean becomes a pressure that swings by a seventh of it.")
    top = lambda tau: flow * (1 - math.exp(-0.8 / 3 / tau)) / (1 - math.exp(-0.8 / tau))  # noqa: E731
    waves = lambda t, tau: 93.75 + 2 * sum((flow * math.sin(r(60 * n)) / (n * math.pi) * cmath.exp(1j * n * w * (t - 0.4 / 3)) / (1 + 1j * n * w * tau)).real for n in range(1, 1500))  # noqa: E731
    a("example 1, highest and lowest", _all([(top(1.5), "111"), (top(1.5) * math.exp(-1.6 / 3 / 1.5), "78"), (top(0.75), "128"), (top(0.75) * math.exp(-1.6 / 3 / 0.75), "63"), (math.exp(-0.533 / 1.5), "0.70"), (111 * 0.70, "78")]) and all(close(waves(0.8 / 3, tau), top(tau), rel=2e-3) for tau in (1.5, 0.75)), says="The pressure swings between 63 and 128.")
    p, q = _pair(-0.06, 0.52, 0.92, 0.36)
    long, short, tilt, start = _axes(p, q)
    a("example 2, the arrows", near(p, 0.15 + 0.20j) and near(q, -0.21 + 0.72j) and close(abs(p), 0.25) and close(abs(q), 0.75) and _all([(math.degrees(cmath.phase(p)), "53.1"), (math.degrees(cmath.phase(q)), "106.3"), (tilt, "79.7"), (start, "26.6")]) and close(long, 1) and close(short, 0.5), says="Between 0.50 and 1.00 metres a second")
    clock = lambda deg: round(720 + deg / 360 * 12.42 * 60)  # noqa: E731
    a("example 2, the times", [divmod(clock(start + 90 * k), 60) for k in range(4)] == [(12, 55), (16, 1), (19, 8), (22, 14)] and rounds_to(math.sqrt(0.9**2 - 0.5**2), "0.75"), says="Strongest at 12:55 and 19:08, weakest at 16:01 and 22:14.")
    x, y = lambda t: 30 * math.cos(r(t)) + 20 * math.sin(r(t)), lambda t: 20 * math.cos(r(t)) + 30 * math.sin(r(t))
    p, q = _pair(30, 20, 20, 30)
    a("example 3", near(p, 30) and near(q, 20j) and all(close(x(t), 36.056 * math.cos(r(t - 33.69)), rel=1e-3, abs_=1e-2) and close(y(t), 36.056 * math.cos(r(t - 56.31)), rel=1e-3, abs_=1e-2) for t in range(0, 360, 15)) and close(56.3 - 33.7, 22.6) and _axes(p, q)[:3] == (50, 10, 45) and close(max(math.hypot(x(t), y(t)) for t in range(360)), 50), says="The gap is 45, and the shaft wants 50.")

    pascal = [_arrows(lambda t: math.cos(t) ** 4, n, 360).real for n in (0, 2, 4)]
    three = lambda t: 5 + 2 * math.cos(t) - 6 * math.sin(3 * t)  # noqa: E731
    a(1, near(_arrows(lambda t: 6 * math.cos(2 * t), 2, 360), 3) and near(_arrows(lambda t: 4 * math.sin(t), 1, 360), -2j) and near(_arrows(three, 3, 360), 3j) and near(_arrows(three, 1, 360), 1) and near(_arrows(lambda t: math.cos(t - math.pi / 3), 1, 360), 0.25 - 0.4330127j, 1e-6) and all(close(v, u) for v, u in zip(pascal, (3 / 8, 1 / 4, 1 / 16), strict=True)), says="(a) 3 and 3. (b) −2i and 2i. (c) 5; 1 and 1; 3i and −3i. (d) 0.25 ∓ 0.433i. (e) 1/16, ¼, ⅜, ¼, 1/16; the mean is ⅜.")
    f = lambda t: 2 + 6 * math.cos(t) + 8 * math.sin(t) - 2 * math.sin(2 * t)  # noqa: E731
    slope = lambda t: -6 * math.sin(t) + 8 * math.cos(t) - 4 * math.cos(2 * t)  # noqa: E731
    late = lambda t: f(t - math.pi / 2)  # noqa: E731
    a(2, near(_arrows(f, 1, 360), 3 - 4j) and near(_arrows(f, 2, 360), 1j) and near(_arrows(f, -1, 360), 3 + 4j) and rounds_to(math.degrees(math.atan2(8, 6)), "53.1") and near(_arrows(lambda t: f(t) ** 2, 0, 360), 56) and near(_arrows(late, 1, 360), -4 - 3j) and near(_arrows(late, 2, 360), -1j) and near(_arrows(slope, 1, 360), 4 + 3j) and near(_arrows(slope, 2, 360), -2) and near(_arrows(slope, 0, 360), 0), says="(a) 3 + 4i and −i; f = 2 + 6 cos x + 8 sin x − 2 sin 2x. (b) 10, at 53.1°. (c) 56. (d) 2, −4 − 3i, −i. (e) 0, 4 + 3i, −2.")
    grow = lambda t: math.exp(t if t < math.pi else t - 2 * math.pi)  # noqa: E731
    a(3, all(near(_arrows(grow, n, 20000), (-1) ** n * math.sinh(math.pi) / (math.pi * (1 - 1j * n)), 2e-3) for n in (0, 1, 2, -3)) and _all([(math.exp(math.pi), "23.14"), (math.exp(-math.pi), "0.04"), (math.cosh(math.pi), "11.59"), (math.pi / math.tanh(math.pi), "3.153"), (1 + 2 * (0.5 + 0.2 + 0.1 + 0.0588 + 0.0385), "2.795"), (2 / 5.5, "0.36")]) and close(sum(1 / (1 + n * n) for n in range(-100000, 100001)), 3.15335, rel=1e-4), says="(a) (−1)ⁿ sinh π/(π(1 − in)). (b) Like 1/n, because of the jump. (c) 11.59. (d) 3.153.")
    a(4, _axes(4, 1)[:3] == (5, 3, 0) and _axes(2, 3)[:3] == (5, 1, 0) and _axes(2, 2j)[:3] == (4, 0, 45) and _pair(5, 0, 0, 3) == (4, 1), says="(a) 5 and 3, left, along the real axis. (b) 5 and 1, right, along the real axis. (c) A line of the half length 4 at 45°. (d) A circle, radius 3, right. (e) 4 and 1.")

    def square(t):
        side, rest = divmod(t / (math.pi / 2), 1)
        return 1j ** int(side) * (1 + rest * (1j - 1))

    a(5, all(near(_arrows(square, n), 8 / (math.pi * n) ** 2 if n % 4 == 1 else 0, 1e-5) for n in range(-8, 10)) and _all([(8 / math.pi**2, "0.811"), (8 / math.pi**2 / 9, "0.090"), (8 / math.pi**2 / 25, "0.032"), (8 / math.pi**2 * (1 + 1 / 9), "0.901"), (math.sqrt(0.5), "0.707")]) and close(0.811 - 0.090, 0.721) and close(sum(8 / (math.pi * n) ** 2 for n in range(-39999, 40000, 4)), 1, rel=1e-4), says="(a) n = 1, 5, 9, … and −3, −7, … (b) 8/(π²n²). (c) 0.901 against 1 and 0.721 against 0.707. (d) Seen from the first arrow it turns four times in a round.")
    coils = lambda t, late, how=(1, 1, 1): sum(h * turn(120 * k) * math.cos(r(t - s)) for k, (s, h) in enumerate(zip(late, how, strict=True)))  # noqa: E731
    a(6, all(near(coils(t, (0, 120, 240)), 1.5 * turn(t)) and near(coils(t, (0, 240, 120)), 1.5 * turn(-t)) and near((turn(120) - turn(240)) * math.cos(r(t)), 1j * math.sqrt(3) * math.cos(r(t))) for t in range(0, 360, 25)) and close(abs(230 + 230 * turn(240) + 207 * turn(480)) / 2, 11.5) and 667 / 2 == 333.5 and rounds_to(100 * 11.5 / 333.5, "3.4"), says="(a) 3/2, turning to the left. (b) It runs backwards; one swaps two wires. (c) One swing is left, and a swing cannot start a motor. (d) 3.4 per cent.")
    cut = lambda t: 53.5 * turn(-t) - 45 * turn(t)  # noqa: E731
    edge = min((cut(k / 1000) for k in range(-9000, 9000)), key=lambda z: abs(z.imag - 4.9))
    a(7, close(53.5 + 45, 98.5) and close(53.5 - 45, 8.5) and near(cut(0), 8.5) and near(cut(90), -98.5j) and rounds_to(8.5 - edge.real, "0.011") and rounds_to(8.5 * 4.9**2 / (2 * 98.5**2), "0.011") and rounds_to(17 / math.sqrt(3), "9.8") and all(close(_axes(-45 * turn(120 * k), 53.5)[2] % 180, v) for k, v in enumerate((90, 150, 30))), says="(a) $$D\\,e^{-i\\omega t} - r\\,e^{i\\omega t}$$. (b) An ellipse, 98.5 and 8.5 mm. (d) 0.011 mm. (e) The short axis has two ends.")
    a(8, _all([(math.sin(r(20)), "0.342"), (100 * math.sin(r(20)) ** 2, "11.7"), (0.037 * 360, "13.3")]) and close(66.5 * 0.2, 13.3) and 0.1 / 589e-9 > 1e5 and 1.36 * 0.1 / 589e-9 > 2e5 and all(near((turn(-13.3) * turn(t) + turn(-13.3) * turn(-t)) / 2, turn(-13.3) * math.cos(r(t))) for t in range(0, 360, 30)), says="(a) Two arrows of A/2, both turned with α. (b) 11.7 per cent, and nothing. (c) The closed left eye; the right one is black. (d) It is turned by 13.3° to the right.")
    a(9, _all([(3e8 / 24.1e9 * 1000, "12.4"), (2400 / 12.4, "194"), (100 / 81, "1.2")]) and all(near(u, v) for u, v in zip(_pair(1, 0, 0, 0.8), (0.9, 0.1), strict=True)) and close(0.1**2 / 0.9**2, 1 / 81), says="(a) 194 turns a second to the left, or to the right. (b) cos ωt is the same for both. (c) 0.9 and 0.1; 1.2 per cent. (d) Both arrows in turns; ask for one that lasts.")
    w = 2 * math.pi / 60
    a(10, _all([(15 * w, "1.571"), (120 * w, "12.57"), (0.05 / 1.571**2, "0.0203"), (0.2 / 12.57**2, "0.0013"), (0.5 * 0.020 * 3600, "36"), (w, "0.1047"), (0.001 / 0.1047**2, "0.09"), (0.0203 / 0.00127, "16"), (math.degrees(0.02 / 9.81), "0.1")]) and 1 / w > 9.5 and 0.001 / (10 * w) ** 2 < 0.001 < 0.001 / (9 * w) ** 2, says="(a) Divide by −(nω)². (b) 2 cm and 1.3 mm. (c) 36 m. (d) 9 cm; from n = 10 on. (e) The fast one.")
    part = math.sin(r(48.85))
    earth, own = r(360 * part) / (23.93 * 3600), 2 * math.pi / 16.4
    a(11, _all([(360 * part, "271"), (360 * part / 23.93, "11.3"), (part, "0.753"), (23.93 / 0.753, "31.8"), (own, "0.383"), (earth * 1e5, "5.49"), (3 * 5.49e-5 / 0.383 * 1e5, "43"), (8.2 * 5.49e-5, "0.00045"), (2 * math.pi * math.sqrt(67 / 9.81), "16.4")]) and all(close(-s * s - 2 * earth * s + own**2, 0, abs_=1e-12) for s in (-earth + math.sqrt(own**2 + earth**2), -earth - math.sqrt(own**2 + earth**2))), says="(a) −Ω ± √(ω₀² + Ω²). (b) With the clock (north of the equator), with the speed Ω. (c) 31.8 hours, 23.93 hours, never. (d) 0.43 mm.")
    a(12, [n for n in sorted(range(-6, 6), key=abs) if (n - 1) % 3 == 0][:4] == [1, -2, 4, -5] and all((-2) % m for m in range(3, 30)) and close(math.pi * sum(n * (8 / (math.pi * n) ** 2) ** 2 for n in range(-3999, 4000, 4)), 2, rel=1e-6) and rounds_to(math.pi**3 / 32, "0.9689") and rounds_to(1 - 0.0370 + 0.0080 - 0.0029, "0.9681"), says="(a) n − 1 is a multiple of m; 1, −2, 4, −5. (b) −2 is not a multiple of m. (c) As shown. (d) πab. (e) 1 − 1/27 + 1/125 − … = π³/32.")
    six = lambda n: (1 - turn(-90 * n)) / (1j * n * math.pi / 2)  # noqa: E731
    a(13, all(near(_area(lambda s, n=n: cmath.exp(-1j * n * s), 0, math.pi / 2) / (math.pi / 2), six(n), 1e-6) for n in (1, 2, 3)) and abs(six(4)) < 1e-9 and rounds_to(abs(six(1)), "0.90") and rounds_to(math.degrees(cmath.phase(six(1))), "-45") and all(near(turn(3 * t) * (1 + math.cos(r(t))), turn(3 * t) + turn(4 * t) / 2 + turn(2 * t) / 2) for t in range(0, 360, 40)), says="(a) $$e^{-in\\cdot15^\\circ}$$. (b) $$(1 - e^{-in\\pi/2})/(in\\pi/2)$$, and 1 for n = 0. (c), (d), (e) No. (f) 0 for n = 0, otherwise 1.")

    found, total = _chain("002255")
    kept = [(t, j) for t, j in found if abs(j) > 1e-9]
    one, two = _coded("002255", 1), _coded("002255", -1)
    back = [j * cmath.exp(-2j * math.pi * t / total) for t, j in kept]
    a("paper, the triangle", rounds_to(total, "6.83") and [round(t, 9) for t, _ in kept] == [0, 2, 4] and _all([(720 / total, "105.4"), (1440 / total, "210.9"), (total / 4 / math.pi**2, "0.173"), (abs(one), "0.88"), (abs(two), "0.26"), (math.degrees(cmath.phase(one)), "-150.4"), (math.degrees(cmath.phase(two)), "-119.6")]) and all(near(u, v, 0.008) for u, v in zip(back, (1.71 + 0.71j, 1.23 + 0.70j, 1.48 + 1.10j), strict=True)) and near(sum(back), 4.42 + 2.51j, 0.007) and near(one, -0.765 - 0.434j, 1e-3) and near(two, -0.128 - 0.226j, 1e-3) and near(0.173 * (0.74 + 1.30j), 0.128 + 0.226j, 2e-3) and _all([(_axes(one, two)[0], "1.14"), (_axes(one, two)[1], "0.62"), (_axes(one, two)[2], "-135")]), says="That is the slanted side of the triangle")
    bottle, house = "0005676644422123", "11172206667666444444222"
    p, q = _coded(bottle, 1), _coded(bottle, -1)
    a("paper, the bottle", _all([(abs(p), "0.65"), (abs(q), "1.98"), (math.degrees(cmath.phase(p)), "59.4"), (math.degrees(cmath.phase(q)), "120.6"), (_axes(p, q)[0], "2.64"), (_axes(p, q)[1], "1.33"), (_axes(p, q)[2], "90")]), says="an upright bottle")

    def printed(code):
        p, q = _coded(code, 1), _coded(code, -1)
        a1, b1, c1, d1 = (p + q).real, (1j * (p - q)).real, (p + q).imag, (1j * (p - q)).imag
        angle = math.atan(2 * (a1 * b1 + c1 * d1) / (a1**2 + c1**2 - b1**2 - d1**2)) / 2
        same = close(a1**2 + b1**2 + c1**2 + d1**2 - 2 * (a1 * d1 - b1 * c1), 4 * abs(q) ** 2)
        return math.degrees(angle), abs(p * cmath.exp(1j * angle) + q * cmath.exp(-1j * angle)), _axes(p, q), same

    five = [printed(c) for c in (bottle, house, "5412343001010007711075454506541344446", "00466026046246532671240224", "003107045476445715345041331420600")]
    a("paper, the printed formula", rounds_to(five[1][0], "24.4") and rounds_to(five[1][1], "2.64") and rounds_to(five[1][2][0], "3.54") and [close(v[1], v[2][0]) for v in five] == [True, False, True, False, False] and all(v[3] for v in five), says="It has found the short axis.")
    found, total = _chain(bottle)
    steps = [(math.sqrt(2) if d % 2 else 1.0, cmath.exp(1j * math.pi * d / 4)) for d in map(int, bottle)]
    way, at = [], 0j
    for (t, _), (long, step) in zip(found, steps, strict=True):
        way += [(t + long * k / 20, at + long * step * k / 20) for k in range(20)]
        at += long * step
    middle = sum(long * (z + long * step / 2) for (long, step), z in zip(steps, [way[20 * k][1] for k in range(16)], strict=True)) / total
    worst = []
    for last in (1, 2):
        rest = [z - middle - sum(_coded(bottle, n) * cmath.exp(2j * math.pi * n * t / total) for n in range(-last, last + 1) if n) for t, z in way]
        worst.append(max(max(abs(z.real), abs(z.imag)) for z in rest))
    a("paper, the largest error", rounds_to(worst[0], "0.82") and rounds_to(worst[1], "1.09"), says="More arrows, and a larger error?")


# ----- 17.4 the Fourier transform -----


def _hat(g, f, start, stop, steps=20000):
    """The transform of g at the frequency f, by midpoints."""
    h = (stop - start) / steps
    return h * sum(g(start + (k + 0.5) * h) * cmath.exp(-2j * math.pi * f * (start + (k + 0.5) * h)) for k in range(steps))


def _sinc(x):
    return 1.0 if abs(x) < 1e-12 else math.sin(math.pi * x) / (math.pi * x)


def _swing(push, f, stop, more, steps=40000):
    """y'' + (2 pi f)^2 y = push(t) from rest; gives (y, y') at the time stop + more, by turning arrows."""
    w, h, z = 2 * math.pi * f, stop / steps, 0j
    turn = cmath.exp(1j * w * h)
    for k in range(steps):
        z = z * turn + push((k + 0.5) * h) * h * cmath.exp(0.5j * w * h)
    z *= cmath.exp(1j * w * more)
    return z.imag / w, z.real


@page(S + "the-fourier-transform/")
def _(a):
    pi = math.pi
    near = lambda z, w, e=1e-6: abs(z - w) < e  # noqa: E731
    one = lambda t: 1.0  # noqa: E731
    a("step 1, the table", _all([(_sinc(0.25) / 4, "0.2251"), (_sinc(0.25) / 8, "0.1125"), (_sinc(0.25) / 16, "0.0563"), (_sinc(0.25), "0.900")]) and all(near(_hat(one, n / L, -0.5, 0.5) / L, _sinc(n / L) / L) for L in (4, 8) for n in (1, 3, 5)), says="The number L · c does not move.")
    push = lambda t: 1.0 if t < 0.5 else 0.4  # noqa: E731
    y, v = _swing(push, 0.7, 1.3, 0.9)
    a("step 4, what a push leaves", close(math.hypot(v, 2 * pi * 0.7 * y), abs(_hat(push, 0.7, 0, 1.3)), rel=1e-3) and math.hypot(*_swing(one, 1, 1, 0.3)) < 1e-6 and close(math.hypot(_swing(one, 1, 0.5, 0)[1], 2 * pi * _swing(one, 1, 0.5, 0)[0]), 0.5 * _sinc(0.5), rel=1e-6), says="the swinging that it leaves behind in a swing of this frequency")
    bell = lambda t: math.exp(-pi * t * t)  # noqa: E731
    a("step 5, four transforms", all(near(_hat(lambda t: math.exp(-2 * t), f, 0, 12), 1 / (2 + 2j * pi * f), 1e-5) and near(_hat(lambda t: math.exp(-2 * abs(t)), f, -12, 12), 4 / (4 + 4 * pi * pi * f * f), 1e-5) and near(_hat(bell, f, -6, 6), bell(f), 1e-9) and near(_hat(one, f, -1.5, 1.5), 3 * _sinc(3 * f), 1e-6) for f in (0, 0.3, 1.1)), says="The bell is its own transform.")
    a("step 6, the ends", _all([(1 / (pi * 10.5), "0.030"), ((1 / (pi * 10.5)) ** 2, "0.00092"), (pi * 10.5**2 / math.log(10), "150")]) and near(_hat(lambda t: 1 - abs(t), 1.3, -1, 1), _sinc(1.3) ** 2, 1e-6), says="Fast swings do not feel the push. They feel its edges.")
    a("step 7, two free checks", close(_area(lambda f: 4 / (4 + 4 * pi * pi * f * f), -4000, 4000, 80000), 1, rel=1e-3) and close(_hat(bell, 0, -6, 6).real, 1), says="With t = 0 in one formula and f = 0 in the other you get two checks that cost nothing")
    wave = lambda t: math.cos(4 * pi * t)  # noqa: E731
    a("step 8, a wave that lasts", all(near(_hat(wave, 2, -T / 2, T / 2), T / 2, 1e-6) for T in (2, 4, 8)), says="the hump is ten times as high and ten times as narrow")
    eps, t0 = 0.2, 0.37
    braked = _area(lambda f: _sinc(f) * math.cos(2 * pi * f * t0) * math.exp(-pi * eps**2 * f * f), -20, 20, 20000)
    a("proof, the brake is a mean", close(braked, _area(lambda u: math.exp(-pi * (u - t0) ** 2 / eps**2) / eps, -0.5, 0.5, 20000), rel=1e-6) and close(_area(lambda u: math.exp(-pi * (u - 0.5) ** 2 / 0.0004) / 0.02, -0.5, 0.5, 40000), 0.5, rel=1e-6), says="What has come out is a mean of g around the moment t")

    dense = lambda f: 0.2 * _sinc(0.2 * f)  # noqa: E731
    out = 2 * 0.187 * 0.009
    a("example 1, the click", _all([(_sinc(0.108), "0.981"), (_sinc(0.2), "0.935"), (_sinc(0.32), "0.840"), (dense(0.54), "0.196"), (dense(1), "0.187"), (dense(1.6), "0.168"), (out, "0.0034"), (1 / 0.009, "111")]) and close(1 - 0.168 / 0.196, 1 / 7, rel=0.01) and close(out / 0.005, 2 / 3, rel=0.02) and 1000 < 2 / 0.009 / 0.2 < 1200, says="The filter has made the click a thousand times longer.")
    ring = lambda t, tau=0.05, f0=40: math.exp(-t / tau) * math.cos(2 * pi * f0 * t)  # noqa: E731
    a("example 2, (a) and (b)", all(near(_hat(ring, f, 0, 1, 40000), 0.5 / (20 + 2j * pi * (f - 40)) + 0.5 / (20 + 2j * pi * (f + 40)), 1e-6) for f in (38, 40, 45)) and 21900 < 2 * 2 * pi * 1760 < 22200, says="Height Aτ/2, width 1/(πτ).")
    a("example 2, (c)", _all([(1 / (pi * 0.21), "1.5"), (1 / (pi * 16), "0.020"), (0.020 * 880, "18"), (1.5 / 0.020, "75")]), says="1.5 and 0.020 seconds. The first hump is 75 times as high. Wheel 2 stays in the workshop.")
    a("example 2, (d) and (e)", _all([(1 / (pi * 0.3), "1.06"), (math.exp(-0.5 / 1.5), "0.72"), (0.5 / math.log(1 / 0.72), "1.5")]), says="A long tone that throbs four times a second.")
    a("example 3, the readings", _all([(2 * 6.667 / 10 * 9, "12.0"), (2 * 6.667 / 20 * 9, "6.0"), (2 * 6.667 / 29 * 9, "4.1"), (2 * 6.667 / 31 * 120, "51.6"), (2 * 6.667 / 40 * 120, "40.0"), (12 / 18, "0.667"), (6 / 18, "0.333"), (4.1 / 18, "0.23"), (51.6 / 240, "0.215"), (40 / 240, "0.167"), (120 / 9, "13.3"), (2 * 6.667 / 24 * 120, "67")]) and close(30 / (2 * 6.667 / 24 * 9), 6, rel=0.01), says="The dimmer does nothing at 30 megahertz. The receiver does.")

    a(1, close(2 / 0.5, 4) and rounds_to(4 / (2 * pi * 50), "0.0127") and close(0.5 * 0.5 * 16, 0.5 * 0.5 * 314.159**2 * 0.012732**2, rel=1e-3), says="(a) N s; the momentum. (b) 4 m/s and 12.7 mm. (c) It stands still. (d) 2. (e) A density is no amount.")
    a(2, rounds_to(12 * _sinc(0.5), "7.64") and close(abs(_hat(lambda t: 3.0, 1 / 8, 0, 4)), 12 * _sinc(0.5), rel=1e-6) and all(abs(_hat(lambda t: 3.0, k / 4, 0, 4)) < 1e-6 for k in (1, 2, 3, 4)) and abs(_hat(lambda t: 6.0, 0.5, 0, 2)) < 1e-6 and abs(_hat(lambda t: 6.0, 0.25, 0, 2)) > 1, says="(a) 12. (b) 7.64. (c) ¼, ½, ¾, …; periods 4, 2, 4/3, 1, … s. (d) Only the angles. (e) Still 12; the first zero moves to ½.")
    a(3, _all([(abs(1 / (3 + 3j)), "0.236"), (3 / (2 * pi), "0.477"), (math.sqrt(891) / (2 * pi), "4.75"), (math.sqrt(891), "29.8")]) and near(_hat(lambda t: math.exp(-3 * abs(t)), 0.4, -9, 9), 6 / (9 + 4 * pi * pi * 0.16), 1e-5) and close(math.degrees(cmath.phase(1 / (3 + 3j))), -45), says="(a) 1/(3 + 2πif); ⅓. (b) 0.236 at −45°. (c) 4.75. (d) 6/(9 + 4π²f²). (e) 1.")
    s = 0.3
    a(4, near(_hat(lambda t: math.exp(-t * t / (2 * s * s)), 0.6, -4, 4), s * math.sqrt(2 * pi) * math.exp(-(0.6**2) / (2 * (1 / (2 * pi * s)) ** 2)), 1e-8) and _all([(1 / (2 * pi * 0.1), "1.59"), (1 / (2 * pi * 0.001), "159"), (1 / math.sqrt(2 * pi), "0.399"), (1000 / (2 * pi * 25), "6.4")]), says="(a) $$s\\,e^{-\\pi s^2f^2}$$ with $$s = \\sigma\\sqrt{2\\pi}$$. (b) 1.59 Hz and 159 Hz. (c) 0.399. (d) Impossible; it needs about 6 ms.")
    a(5, near(_hat(lambda t: math.exp(-t * t / 2), 1.3 / (2 * pi), -9, 9) / math.sqrt(2 * pi), math.exp(-(1.3**2) / 2), 1e-7) and rounds_to(5529 / (2 * pi), "880") and rounds_to(1.33 / (2 * pi), "0.21") and close(_area(lambda w: 2 / (1 + w * w), -4000, 4000, 200000) / (2 * pi), 1, rel=1e-3), says="(a) 2/(1 + 4π²f²); 2/(1 + ω²); √(2/π)/(1 + ω²). (b) C. (c) A and B; only A. (d) Yes, in radians. (e) Test one formula with a function that you know.")
    left = lambda f, T: 4 * (0.4 / T**2) / 9.81 * math.sin(pi * f * T / 2) ** 2  # noqa: E731
    belt = lambda T: (lambda t: -((2 * pi * 3.62) ** 2) * (0.4 / T**2) / 9.81 * (1 if t < T / 2 else -1))  # noqa: E731
    rest = [math.hypot(y, v / (2 * pi * 3.62)) for y, v in (_swing(belt(T), 3.62, T, 0.1) for T in (0.55, 0.83))]
    a(6, close(rest[1], left(3.62, 0.83), rel=1e-3) and rest[0] < 1e-3 and _all([(2 / 3.62, "0.55"), (4 / 3.62, "1.10"), (0.4 / 0.83**2, "0.58"), (0.4 / 0.55**2, "1.32"), (left(3.62, 0.83), "0.24"), (3.5 * 0.24, "0.8"), (3.19 * 0.55, "1.75"), (left(3.19, 0.55), "0.076"), (45 * 0.0763, "3.4"), (2 / 3.19, "0.63"), (2 * 1.322 / 9.81, "0.27"), (3.5 * 0.27, "0.9"), (math.sin(1.03 * pi) ** 2, "0.009")]), says="(a), (b) as shown. (c) 2/f, 4/f, …: 0.55 s, 1.10 s. (d) Nothing, against 0.8 cm. (e) Set 0.63 s. (f) No; leave 0.9 cm of room.")
    blow = lambda x: abs(math.cos(pi * x) / (1 - 4 * x * x))  # noqa: E731
    a(7, near(_hat(lambda t: math.cos(pi * t / 0.005), 160, -0.0025, 0.0025), 0.01 / pi * math.cos(0.8 * pi) / (1 - 4 * 0.64), 1e-9) and _all([(blow(0.2), "0.96"), (blow(0.8), "0.52"), (blow(3.5), "0.00"), (blow(10), "0.00"), (blow(0.012), "1.00"), (blow(0.048), "1.00"), (blow(0.21), "0.96"), (blow(0.6), "0.70"), (pi * 2 / 0.01, "628"), (pi * 2 / 0.0006 / 100, "105"), (5 / 0.3, "17"), (pi / 4, "0.79")]) and blow(1.5) < 1e-12, says="(b) Rubber 0.96, 0.52, 0, 0; steel 1.00, 1.00, 0.96, 0.70. (c) No, it is a zero of the blow. (d) 628 N and 10,500 N. (e) It dents, and it excites too much.")
    a(8, _all([(0.65 / (0.036 / 4), "72"), (0.036 / 4, "0.0090"), (0.65 / (0.037 / 4), "70"), (0.65 / (0.035 / 4), "74"), (2 * 4000 * 0.65 / 100, "52")]) and near(_hat(one, 0.7, -0.5, 0.5), _sinc(0.7), 1e-7), says="(a) sin θ/λ. (b) sin θ = kλ/d. (c) 72 µm. (d) Slit and hair cancel beside the beam. (e) ±2 µm; twice as wide.")
    tail = lambda g, f: _hat(lambda t: g(2 * pi * 100 * t) * math.exp(20 * t), f, -0.6, 0, 60000)  # noqa: E731
    crest, zero, fade = 3000 / (2 * pi * (3000**2 - 100**2)), 100 / (2 * pi * (3000**2 - 100**2)), 200 / (2 * pi * 3000) ** 2
    a(9, close(abs(tail(math.cos, 1000)), 1000 / (2 * pi * (1000**2 - 100**2)), rel=2e-2) and close(abs(tail(math.sin, 1000)), 100 / (2 * pi * (1000**2 - 100**2)), rel=6e-2) and _all([(crest * 1e5, "5.3"), (zero * 1e6, "1.8"), (fade * 1e7, "5.6")]) and close(crest / zero, 30) and 90 < crest / fade < 100, says="(a) f/(2π(f² − f₀²)). (b) f₀/(2π(f² − f₀²)). (c) 30 to 1. (d) About a hundredth of the click. (e) Fade over a few milliseconds, but not at the beginning of a drum beat.")
    a(10, _all([(80 / 3.6, "22.2"), (80 / 3.6 / 0.125, "178"), (12.5 / 10, "1.25"), (12.5 / 7.5, "1.67"), (12.5 * 0.75 - 2.5, "6.9"), (12.5 / 2 - 2.5, "3.75"), (0.06 * 178, "11"), (1 / 0.2, "5")]), says="(a) $$\\hat p(f)\\sum e^{-2\\pi i f kD}$$; at 1/D, 2/D, …. (b) 178 Hz. (c) 1.25 and 1.67. (d) 6.9 cm and 3.75 cm. (e) No. (f) Yes, 5 against 11 Hz.")
    rule = lambda g, h, n=80: h * sum(g(k * h) for k in range(-n, n + 1))  # noqa: E731
    two = lambda t: math.exp(-abs(t))  # noqa: E731
    a(11, _all([(rule(bell, 1) - 1, "0.086"), ((rule(bell, 0.5) - 1) * 1e6, "7"), (rule(two, 0.5), "2.0415"), (0.25 / 6, "0.042"), (pi / math.tanh(pi), "3.153"), (2 * math.exp(-9 * pi) * 1e12, "1.05")]) and close(rule(bell, 0.5) - 1, 2 * math.exp(-4 * pi), rel=1e-5) and close(rule(two, 2 * pi, 20), 2 * pi / math.tanh(pi)) and abs(0.5 * (1 + 2 * (0.455938 + 0.043214 + 0.000851 + 0.000003)) - 1.000006) < 1e-9, says="(a) as shown. (b) The transform at all multiples of 1/h except 0. (c) 0.086, 7 · 10⁻⁶, 10⁻¹². (d) 0.042; the corner. (e) Σ1/(1 + n²) = π coth π.")
    a(12, near(4 * pi / (4 * pi**2 + 4 * pi**2 * 0.49), 1 / (pi * 1.49), 1e-12) and close(_area(lambda x: math.cos(2 * pi * 0.4 * x) / (pi * (1 + x * x)), -2000.0, 2000.0, 400000), math.exp(-0.8 * pi), rel=2e-3) and close(math.exp(-2 * pi * 0.4 / 7) ** 7, math.exp(-0.8 * pi)) and close(math.exp(-2 * pi**2 * 0.09 * (0.5 / 4) ** 2) ** 4, math.exp(-2 * pi**2 * (0.09 / 4) * 0.25)), says="(b) $$\\hat p\\,\\hat q$$ and $$\\hat p(f/n)$$. (c) $$e^{-2\\pi\\lvert f\\rvert}$$ again. (d) The same as that of one flash. (e) Spread σ/√n; the transform of the lamp has a corner at 0.")
    a(13, close(_area(lambda f: 1 / (1 + 4 * pi * pi * f * f), -500, 500, 200000), 0.5, rel=1e-3) and near(-_hat(math.exp, 0.3, -20, 0), 1 / (0.6j * pi - 1), 1e-5) and rounds_to(2 / (4 * pi**2 * 50), "0.001") and close(100 * 1e-5, 0.001) and rounds_to(math.exp(20) / 1e6, "485"), says="(a) ½, the middle of the jump. (b) The transform of $$e^{-t}$$; y = $$e^t$$. (c) As shown. (d) To the right of all poles. (e) At most 0.002. (f) The errors grow like $$e^{ct}$$.")

    tent = lambda x: 1 - abs(x - 1)  # noqa: E731
    net = lambda k: -((1 - cmath.exp(-1j * k)) ** 2) / k**2  # noqa: E731
    piece = lambda k, p, q: (cmath.exp(-1j * k * p) - cmath.exp(-1j * k * q)) / (1j * k)  # noqa: E731
    a("paper, the tent", all(near(_hat(tent, k / (2 * pi), 0, 2), net(k), 1e-6) for k in (1, pi, 3 * pi)) and _all([(net(pi).real, "-0.405"), (net(3 * pi).real, "-0.045")]) and abs(net(2 * pi)) < 1e-12, says="The size falls like 1/k², and this is the main result of the paper in the simplest case")
    a("paper, two factors", near(1j / pi * (piece(pi, 0, 1) - piece(pi, 1, 2)), 4 / pi**2) and rounds_to(2 * pi * math.sqrt(2 * pi), "15.7") and close(_area(lambda k: 4 * math.sin(k / 2) ** 2 / (k * k), 1e-9, 4000.0, 400000) * 2, 2 * pi, rel=1e-3), says="It must be 1/(2π) for each input, as in table B of Problem 5.")
    n = 60
    corners = [(j + 0.5) / n for j in range(n)]
    felt = {}
    for k in (1, 2, 3):
        e = [math.cos(2 * pi * k * x) for x in corners]
        up = [sum(v * max(0.0, x - b) for v, x in zip(e, corners)) for b in corners]
        down = [sum(v * max(0.0, b - x) for v, x in zip(e, corners)) for b in corners]
        felt[k] = sum(u * u for u in up) + sum(u * u for u in down)
    a("paper, sixteen times more slowly", close(felt[1] / felt[2], 16, rel=0.02) and close(felt[1] / felt[3], 81, rel=0.04), says="A wave that is twice as fast is learned sixteen times more slowly.")
    a("paper, the repeated runs", close(14800 / 250, 60, rel=0.02) and rounds_to(2 * pi * 5, "31"), says="From 5 to 50 it is about 60, and by our law it would be 10,000.")


# ----- 17.5 rules of the transform -----


def _widths(g, start, stop, steps=40000):
    """Standard deviations of |g|^2 in time and of its transform in frequency (from the slope), both about 0."""
    h = (stop - start) / steps
    ts = [start + (k + 0.5) * h for k in range(steps)]
    energy = sum(abs(g(t)) ** 2 for t in ts)
    steep = sum(abs((g(t + h / 2) - g(t - h / 2)) / h) ** 2 for t in ts)
    return math.sqrt(sum(t * t * abs(g(t)) ** 2 for t in ts) / energy), math.sqrt(steep / energy) / (2 * math.pi)


def _half_width(size, stop, steps=600):
    """Full width of an even hump at half its height."""
    top = max(size(k * stop / steps) for k in range(steps))
    return 2 * max(k * stop / steps for k in range(steps) if size(k * stop / steps) >= top / 2)


@page(S + "rules-of-the-transform/")
def _(a):
    pi = math.pi
    near = lambda z, w, e=1e-6: abs(z - w) < e  # noqa: E731
    odd = lambda t: (1 + 0.5 * t) * math.exp(-t * t - 0.3 * t**4)  # noqa: E731
    hat = lambda f: _hat(odd, f, -5, 5, 4000)  # noqa: E731
    turn = lambda x: cmath.exp(2j * pi * x)  # noqa: E731
    a("steps 1 to 4, the rules", all(near(_hat(lambda t: odd(t - 0.3), f, -5, 5, 4000), turn(-0.3 * f) * hat(f)) and near(_hat(lambda t: odd(-2 * t), f, -5, 5, 4000), hat(-f / 2) / 2) and near(_hat(lambda t: odd(t) * turn(1.5 * t), f, -5, 5, 4000), hat(f - 1.5)) and near(_hat(lambda t: (odd(t + 1e-5) - odd(t - 1e-5)) / 2e-5, f, -5, 5, 4000), 2j * pi * f * hat(f)) and near(_hat(lambda t: t * odd(t), f, -5, 5, 4000), 1j / (2 * pi) * (hat(f + 1e-4) - hat(f - 1e-4)) / 2e-4) for f in (0.4, -0.9)), says="Ask what happens to one single wave.")
    a("step 2, the tape", _all([(61 / 50, "1.22"), (440 * 1.22, "537"), (200 * 1.22, "244"), (400 * 1.22, "488"), (600 * 1.22, "732"), (1 / 1.5, "0.67")]), says="Faster multiplies, moving adds.")
    a("step 5, energy", close(_area(lambda f: abs(hat(f)) ** 2, -4, 4, 400), _area(lambda t: odd(t) ** 2, -5, 5, 4000), rel=1e-6) and rounds_to(_area(lambda f: _sinc(f) ** 2, -1, 1, 4000), "0.90"), says="Nine tenths of the energy lie in the middle hump")
    a("step 7, peel", all(near(_hat(lambda t: 1.0, f, 2.75, 3.25), 0.5 * _sinc(f / 2) * turn(-3 * f)) for f in (0.2, 1.7)), says="The block is twice as fast and")
    shapes = [(lambda t: math.exp(-pi * t * t), 6, "0.0796", "1.00"), (lambda t: max(0.0, 1 - abs(t)), 1.2, "0.0872", "1.10"), (lambda t: math.cos(pi * t) if abs(t) < 0.5 else 0.0, 0.6, "0.0904", "1.14"), (lambda t: math.exp(-3 * abs(t)), 8, "0.1125", "1.41")]
    products = [math.prod(_widths(g, -w, w)) for g, w, *_ in shapes]
    a("step 8, four shapes", all(rounds_to(q, s[2]) and rounds_to(4 * pi * q, s[3]) for q, s in zip(products, shapes)) and min(products) > 1 / (4 * pi) - 1e-6, says="The bell wins, and this is no accident of our list.")
    comb = lambda s, L=3.0: sum(abs(_hat(lambda t: 1 - abs(t), (n + s) / L, -1, 1, 400)) ** 2 / L for n in range(-60, 61))  # noqa: E731
    a("proof, the comb", all(close(comb(s), 2 / 3, rel=1e-4) for s in (0, 0.3, 0.71)), says="All gaps together are the whole line")

    climb = lambda T: _half_width(lambda f: abs(_hat(lambda t: turn(0.05 * t * t), f, -T / 2, T / 2, 400)), 1.5, 300)  # noqa: E731
    a("example 1, speed", _all([(37 * 1.22, "45.1"), (48000 / 1.22, "39344"), (12 * math.log2(1.22), "3.44"), (537 / 1.22, "440"), (61 / 60, "1.017"), (537 / 1.017, "528"), (67 / 50, "1.34"), (1 / math.sqrt(0.1), "3.2")]), says="The story lasts 37 · 1.22 = 45.1 minutes.")
    a("example 1, pieces", all(abs(climb(T) - w) < 0.02 for T, w in ((1, 1.21), (2, 0.60), (4, 0.32), (5, 0.29), (10, 0.92), (20, 1.94), (3, 0.41))) and climb(6) < 0.53, says="Both are equal when 1/T = rT")
    B = 4258.0
    woken = lambda x, soft: 1e-3 * _hat(lambda t: B / 1000 * _sinc(B / 1000 * t) * (0.5 + 0.5 * math.cos(pi * B / 1000 * t / 2) if soft else 1), 0.8516 * x, -2000 / B, 2000 / B, 1000).real * 1000  # noqa: E731
    a("example 2, the slice", _all([(42.58 * 1.5, "63.87"), (42580 * 0.02, "852"), (5 * 851.6, "4258"), (80 * 851.6, "68128"), (63.87 + 0.068128, "63.938"), (1000 / B, "0.235"), (4000 / B, "0.94"), (8000 / B, "1.88")]) and close(max(woken(x / 20, False) for x in range(60)), 1.12, rel=0.01) and close(woken(3.76, False), -0.07, rel=0.03) and max(woken(x / 20, True) for x in range(60)) < 1.015, says="0.94 ms. Soft edges and horns; a gentle end removes the horns and costs sharpness.")
    a("example 3, the bat", _all([(0.08 / 343 * 1000, "0.23"), (0.003 * 343, "1.0"), (1 / 0.003, "333"), (0.003 * 60000, "180"), (343 / 120000, "0.0029"), (3e8 / 2e9, "0.15"), (0.08 / 343 * 60000, "14")]), says="The length of the call does not appear.")

    a(1, all(near(_hat(lambda t: 3.0, f, -2, 2), 12 * _sinc(4 * f)) and near(_hat(lambda t: 1.0, f, 0, 1), turn(-f / 2) * _sinc(f)) and near(_hat(lambda t: math.cos(20 * pi * t), f, -0.5, 0.5), 0.5 * _sinc(f - 10) + 0.5 * _sinc(f + 10)) for f in (0.3, 1.2)) and rounds_to(abs(_hat(lambda t: 1.0 if t < 1 else -1.0, 0.5, 0, 2)), "1.27") and _sinc(10) < 1e-9, says="(a) 12 sinc 4f. (b) $$e^{-\\pi if}$$ sinc f. (c) ½ sinc(f − 10) + ½ sinc(f + 10). (d) 0 and 1.27. (e) Yes, the areas.")
    a(2, close(abs(1 + turn(-0.5)), 0, abs_=1e-9) and close(abs(1 + turn(-1)), 2) and close(abs(hat(0.7)), abs(_hat(lambda t: odd(-t), 0.7, -5, 5, 4000)), rel=1e-6), says="(a), (b), (c) the meter shows no change. (d) Twice as high. (e) At twice the frequency, twice as wide, half as high. (f) Notches at 500, 1,500, … hertz. A person hears all except (c) and the mere delay in (b).")
    a(3, all(near(_hat(lambda t: 1 - abs(t), f, -1, 1), _sinc(f) ** 2, 1e-6) and near(turn(f) - 2 + turn(-f), -4 * math.sin(pi * f) ** 2) for f in (0.3, 1.4)) and close(_area(lambda f: _sinc(f) ** 2, -400, 400, 80000), 1, rel=1e-3), says="(a) 2i sin(πf) sinc f. (b), (c) sinc² f. (d) It is 1.")
    a(4, close(_area(lambda f: _sinc(f) ** 4, -40, 40, 16000), 2 / 3, rel=1e-5) and close(_area(lambda f: 1 / (1 + f * f) ** 2, -200, 200, 40000), pi / 2, rel=1e-5) and close(1 - _area(lambda f: _sinc(f) ** 2, -10, 10, 20000), 0.01, rel=0.03), says="(a) 2/3. (b) π/2. (c) About 1 per cent.")
    a(5, all(near(_hat(lambda t: t**n * math.exp(-t), 0.3, 0, 40), math.factorial(n) / (1 + 0.6j * pi) ** (n + 1), 1e-5) for n in (1, 2, 3)) and rounds_to(math.sqrt(6 - 4), "1.41"), says="(a) 1/(1 + 2πif)² and 2/(1 + 2πif)³. (b) The mean of t and of t². (c) $$t\\,e^{-t}$$. (d) 2 minutes and 1.41 minutes.")
    a(6, _all([(120 * 1.5, "180"), (12 * math.log2(1.5), "7.0"), (45 / 30, "1.5"), (1000 / 120, "8.3"), (500 / 120, "4.2"), (0.03 * 120, "3.6"), (1 / 0.005, "200")]) and (360 - 60, 540 - 60) == (300, 480), says="(a) 180 Hz, 7 half tones. (b) No: 120, 300, 480. (c) The swings inside a piece are untouched; 1.5 times shorter. (d) Cut where the wave goes on smoothly, within ±4.2 ms. (e) One period against many.")
    a(7, (3300 - 500, 3300 - 3000, 3300 - 300, 3300 - 2800) == (2800, 300, 3000, 500) and all(3250 - (3300 - f) == f - 50 for f in (150, 300, 450)), says="(a) To 2,800 Hz; again 300 to 3,000 Hz. (b) High and low exchanged. (c) The same box again, and 4 times as loud. (d) The voice, 50 Hz too low. (e) No.")
    a(8, _all([((2 * pi / 8) ** 2 * 1.5, "0.93"), (0.02 / (2 * pi / 100) ** 2, "5.1"), ((100 / 8) ** 2, "156"), ((10 * pi) ** 2, "987"), ((10 * pi) ** 2 / 100, "9.9"), (1 / 0.03, "33")]), says="(a) Divide by −(2πf)². (b) 0.93 m/s². (c) 5.1 m. (d) Filter below 0.03 Hz first. (e) An error of 9.9 m/s².")
    half = 2 ** (1 / 12) - 1
    a(9, _all([(55 * half, "3.3"), (880 * half, "52"), (1 / (55 * half), "0.31"), (1 / (880 * half), "0.019"), (8 / half, "135"), (220 * half, "13"), (440 * half, "26"), (1 / half, "16.8")]), says="(a) 3.3 and 52 Hz. (b) 0.31 s and 0.019 s. (c) From about 135 Hz on. (d) Because of the harmonics, and because the middle of a hump is known better than its width.")
    lam = 3e8 / 5.6e9
    a(10, _all([(lam * 100, "5.36"), (24 / lam, "448"), (2 / lam, "37"), (lam / 2, "0.027"), (0.027 * 3e8 / 1000, "8100"), (150e-6 * 1e6, "150"), (1 / 0.032, "31"), (31.25 * lam / 2, "0.8"), (1000 * lam / 2, "27"), (30 - 1000 * lam / 2, "3")]), says="(a) 448 Hz. (b) No. (c) 27 ms. (d) It would be 4,000 km long. (e) 150 m and 0.8 m/s; no.")
    g, w = 0.0177, 226
    z = 1 / (1 / g + 1j * w)
    bell = lambda t: cmath.exp(-pi * (1 + 5j) * t * t)  # noqa: E731
    a(11, close(math.prod(_widths(bell, -5, 5)), math.sqrt(26) / (4 * pi), rel=1e-4) and near(_hat(bell, 0.8, -5, 5), cmath.exp(-pi * 0.64 / (1 + 5j)) / cmath.sqrt(1 + 5j), 1e-6) and close(math.sqrt(g / z.real), math.sqrt(1 + (g * w) ** 2)) and _all([(math.log(2) / (2 * pi * 6.25), "0.0177"), (2 * pi * 36, "226"), (g * w, "4.0"), (5 * math.sqrt(1 + (g * w) ** 2), "21"), (2000 * math.sqrt(g * math.log(2) / (2 * pi)), "88")]), says="(a) −bt; how fast the pitch falls. (b) $$\\sigma_t^2 = 1/(4\\pi a)$$ and $$\\sigma_f^2 = (a^2+b^2)/(4\\pi a)$$. (c), (d) as shown. (e) 21 fs.")
    hb, m, k = 1.055e-34, 9.11e-31, 2.307e-28
    q = m * k / hb**2
    a(12, _all([(1e11 / q, "5.3"), (k * q / 2 * 1e18, "2.18"), (k * q / 2 / 1.602e-19, "13.6")]) and all(hb**2 * (q * s) ** 2 / (2 * m) - k * q * s > -k * q / 2 for s in (0.8, 1.2)), says="(a), (b) as shown. (c) −mk²/(2ħ²), at q = mk/ħ². (d) 5.3 · 10⁻¹¹ m; 13.6 eV. (e) $$e^{-qr}$$; narrow is fast.")
    a(13, rounds_to(math.exp(-9 * pi) * 1e13, "5") and 300 * math.log(30 * pi) - math.lgamma(301) < -7, says="(a), (b) as shown. (c) g = 0 everywhere. (d) Neither exists exactly. (e) 5 · 10⁻¹³; in practice both ends can be had well enough.")
    reed = lambda s: s * math.log(math.sqrt(10)) * 3 / (2 * pi * s)  # noqa: E731
    a("paper, the reed", all(rounds_to(reed(s), "0.55") for s in (0.2, 1, 30)) and _all([(math.log(math.sqrt(10)), "1.15"), (3 / (2 * pi), "0.477"), (2 * reed(1), "1.10")]), says="has disappeared.")
    partner = lambda t, u=40.0, n=40000: sum((math.cos(t + x) - math.cos(t - x)) / x for x in ((j + 0.5) * u * pi / n for j in range(n))) * u * pi / n / pi  # noqa: E731
    a("paper, the sign of (1.7)", close(partner(1.0), -math.sin(1.0), rel=0.02), says="It is minus the sine.")
    a("paper, the pair", close(_area(lambda t: t * t / (1 + t * t) ** 2, -2000, 2000, 400000) / _area(lambda t: 1 / (1 + t * t) ** 2, -2000, 2000, 400000), 1, rel=2e-3) and _area(lambda t: t**4 / (1 + t * t) ** 2, -200, 200, 40000) > 390 and rounds_to(50 * math.erfc(3 / math.sqrt(2)), "0.1"), says="so the area under it is infinite")


# ----- 17.6 convolution -----


def _fold(g, h):
    """The convolution of two lists."""
    out = [0.0] * (len(g) + len(h) - 1)
    for i, x in enumerate(g):
        for j, y in enumerate(h):
            out[i + j] += x * y
    return out


def _circle(values, back=False):
    """The transform of a list on a circle, and the way back (divided by the number of places)."""
    n = len(values)
    sign = 1 if back else -1
    out = [sum(v * cmath.exp(sign * 2j * math.pi * (k * m % n) / n) for m, v in enumerate(values)) for k in range(n)]
    return [z / n for z in out] if back else out


@page(S + "convolution/")
def _(a):
    pi = math.pi
    a("step 1, the table", _fold([3, 0, 2], [4, 2, 1]) == [12, 6, 11, 4, 2] and 302 * 421 == 127142 and 12 * 10000 + 6 * 1000 + 11 * 100 + 42 == 127142 and sum([12, 6, 11, 4, 2]) == 35, says="The columns are 12, 6, 11, 4, 2")
    a("step 3, a block over a block", all(close(_area(lambda u: 1.0 if 0 < t - u < 1 else 0.0, 0, 1, 4000), want, abs_=1e-3) for t, want in ((0.3, 0.3), (1.0, 1.0), (1.5, 0.5))), says="Out comes a *tent*.")
    g = lambda t: math.exp(-pi * t * t)  # noqa: E731
    h = lambda t: math.exp(-3 * abs(t))  # noqa: E731
    both = lambda t: _area(lambda u: g(u) * h(t - u), -4, 4, 800)  # noqa: E731
    a("step 5, the theorem", all(abs(_hat(both, f, -7, 7, 1400) - _hat(g, f, -5, 5, 2000) * _hat(h, f, -9, 9, 6000)) < 2e-4 for f in (0.0, 0.3, 0.8)), says="is an ordinary product in the waves")
    a("step 6, the table of the mean", _all([(_sinc(0.25), "0.90"), (_sinc(0.5), "0.64"), (_sinc(1.5), "−0.21"), (_sinc(2.5), "0.13")]) and all(abs(_sinc(n)) < 1e-12 for n in (1, 2)), says="It stands on its head.")
    a("step 7, spreads", _all([(math.hypot(3, 4), "5"), (math.hypot(10, 1), "10.05")]), says="The larger blur wins nearly alone.")
    tau = 11 / math.log(1e6)
    a("example 1, the dome", _all([(math.log(1e6), "13.82"), (tau, "0.796"), (0.25 / tau, "0.314"), (1 - math.exp(-0.25 / tau), "0.27"), (tau * math.log(10), "1.83"), (100 - 100 * math.exp(-0.25 * math.log(1e6) / 0.6), "99.7"), (100 - 100 * math.exp(-2 / tau), "92")]) and close(tau * math.log(10), 11 / 6), says="A note must last a sixth of the reverberation time")
    eleven = sum(math.cos(2 * pi * k / 7) for k in range(-5, 6)) / 11
    a("example 2, the bridge", _all([(_sinc(11 / 7), "−0.20"), (eleven, "−0.204"), (math.cos(4 * pi / 7), "−0.223"), (math.cos(6 * pi / 7), "−0.901"), (4000 + 1500 * eleven, "3694"), (4000 + 1500 * eleven * math.cos(6 * pi / 7), "4276")]) and close(eleven, math.sin(11 * pi / 7) / (11 * math.sin(pi / 7))), says="from 3,694 on Wednesday to 4,276 on Saturday and Sunday")
    a("example 2 (d)", _all([(sum(1.02**-k for k in range(7)) / 7, "0.943"), (1.02**-3, "0.942")]) and abs(sum(math.cos(2 * pi * k / 7) for k in range(7))) < 1e-12, says="5.7 per cent, or three days.")
    block = _circle([0.1] * 10 + [0] * 110)
    a("example 3, the lost waves", [k for k in range(1, 61) if abs(block[k]) < 1e-9] == [12, 24, 36, 48, 60] and rounds_to(abs(block[59]), "0.026") and _all([(1 / 0.026, "38"), (0.9 / 0.82, "1.10"), (0.026 / (0.026**2 + 0.01), "2.4"), (50 / 3.6 / 250 * 100, "5.6")]), says="12, 24, 36, 48 and 60 swings")

    a(1, _fold([2, 1, 3], [1, 0, 2]) == [2, 1, 7, 2, 6] and _fold(_fold([1, 1], [1, 1]), [1, 1]) == [1, 3, 3, 1] and _fold([1] * 6, [1] * 6) == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1] and _fold([1, 2], [3, 2]) == [3, 8, 4], says="(a) (2, 1, 7, 2, 6). (b) (1, 3, 3, 1). (c) 1, 2, …, 6, …, 2, 1: the ways to each sum. (d) Differences; running sums. (e) (3, 2).")
    over = lambda t: 2 * max(0.0, min(1, t) - max(0, t - 3))  # noqa: E731
    a(2, all(close(over(t), w) for t, w in ((0.5, 1), (1, 2), (2, 2), (3, 2), (3.75, 0.5))) and over(4) == 0 and close(_area(over, 0, 4, 4000), 6, rel=1e-6) and 7 + 3 == 10 and 7 - 3 == 4, says="(a) 0 and 4. (b) From 1 to 3, height 2. (c) 1, 2, 0.5. (d) Steeper edges, the same top. (e) 7 s and 3 s.")
    a(3, all(close(_area(lambda u: math.exp(-u - 2 * (t - u)), 0, t, 2000), math.exp(-t) - math.exp(-2 * t), rel=1e-6) and close(_area(lambda u: math.exp(-u - (t - u)), 0, t, 2000), t * math.exp(-t), rel=1e-9) for t in (0.4, 1.7)) and rounds_to(math.log(2), "0.69") and close(math.exp(-math.log(2)) - math.exp(-2 * math.log(2)), 0.25), says="(a) $$e^{-t}-e^{-2t}$$. (b) $$t\\,e^{-t}$$. (d) At t = 0.69, with the value ¼.")
    a(4, close(math.hypot(3, 4), 5) and rounds_to(_area(lambda u: 2 * math.cos(2 * pi * u), -0.25, 0.25, 2000), "0.637") and abs(_area(lambda u: math.cos(2 * pi * (0.3 - u)), -0.5, 0.5, 2000)) < 1e-9, says="(a) A bell with the spread 5 around 7. (b) sinc t; the second time changes nothing. (c) 0 and 0.637 cos 2πt. (d) g(t − 2) − g(t). (e) 1 on the left half, −1 on the right half.")
    ring = [z.real for z in _circle([x * y for x, y in zip(_circle([1, 0, 0, 2]), _circle([1, 0.5, 0, 0]))], back=True)]
    a(5, _fold([1, 0, 0, 2], [1, 0.5]) == [1, 0.5, 0, 2, 1] and all(close(x, y, abs_=1e-9) for x, y in zip(ring, (2, 0.5, 0, 2))) and 191 * 48000 == 9168000, says="(a) (1, ½, 0, 2, 1). (b) (2, ½, 0, 2). (c) One. (d) About 9.2 million.")
    sun = 2 * math.tan(math.radians(0.265))
    a(6, _all([(sun, "0.00925"), (1 / sun, "108"), (800 * sun, "7.4"), (10 / sun / 100, "10.8"), (1000 * sun, "9")]) and rounds_to(100 * sun, "0.9"), says="(a) A disc of the width d/108. (b) Hole ∗ disc of the Sun. (c) Disc 7.4 cm against 0.5 cm; close by one sees the slit. (d) 10.8 m. (e) 9 cm. (f) They become crescents.")
    size = lambda bits, f: abs(sum(cmath.exp(-2j * pi * f * n) for n in bits))  # noqa: E731
    low = min(size((0, 1, 3), k / 4000) for k in range(2001))
    a(7, size((0, 1, 2, 3), 0.25) < 1e-12 and size((0, 1, 2, 3), 0.5) < 1e-12 and _all([(size((0, 1, 3), 0), "3"), (size((0, 1, 3), 0.25), "1"), (size((0, 1, 3), 1 / 3), "1.73"), (size((0, 1, 3), 0.5), "1"), (low, "0.61"), (1 / low, "1.6"), (size((0, 1, 2, 3), 0.24), "0.18"), (1 / size((0, 1, 2, 3), 0.24), "5.5")]), says="(a) At ¼ and ½. (b) 3, 1, 1.73, 1. (d) 1.6 times. (e) A quarter of the light.")
    a(8, close(1 / 0.002, 500) and rounds_to(_sinc(0.25), "0.90") and rounds_to(0.25 / 8000 * 1000, "0.03") and close(10 / 0.002, 5000) and rounds_to(10 * math.log10(5000), "37"), says="(a) bang ∗ h. (b) 500, 1,000, 1,500 … Hz. (c) 0.03 ms. (d) Yes, except near these frequencies. (e) $$\\lvert\\hat x\\rvert^2$$ is constant. (f) The glide, by a factor of 5,000 in energy.")
    share = (1, 0.7, 0.5, 0.3, 0.2, 0.1)
    beds = lambda plan: [sum(plan[(d - n) % 7] * share[n] for n in range(6)) for d in range(7)]  # noqa: E731
    old, new = beds((12, 12, 12, 12, 12, 4, 4)), beds((19, 10, 10, 11, 10, 4, 4))
    a(9, _all(list(zip(old, ("24.0", "27.2", "29.6", "31.2", "32.8", "25.6", "20.0")))) and _all(list(zip(new, ("30.0", "29.6", "29.5", "29.9", "29.9")))) and close(sum(old) / 7, 27.2) and close(68 / 7 * sum(share), 27.2), says='(b) 32.8 and 20. (c) 27.2. (d) About 3; yes, just. (e) "It does not look at the clock."')
    p = [1, 1, 1, -1, -1, 1, -1]
    got = [1, 1, 1, 0, 1, 2, 1, -2, 0, 1, -1, -1]
    pair = [x + y for x, y in zip(_fold([1] * 7, [1] * 7) + [0, 0], [0, 0] + _fold([1] * 7, [1] * 7))]
    a(10, _fold(p, p[::-1]) == [-1, 0, -1, 0, -1, 0, 7, 0, -1, 0, -1, 0, -1] and [sum(x * y for x, y in zip(p, got[k:])) for k in range(6)] == [3, 2, -3, 3, 8, 0] and pair[6:9] == [12, 12, 12] and rounds_to(math.sqrt(7), "2.6"), says="(a) 7 in the middle, else 0 or −1. (b) A tent; two walls melt into one. (c) √7 = 2.6; a gain of 2.6. (d) 4 steps after the beginning, with the sum 8.")
    a(11, _all([(_sinc(1 / math.sqrt(10)) ** 10, "0.182"), (_sinc(1 / math.sqrt(30)) ** 30, "0.190"), (math.exp(-pi**2 / 6), "0.193"), (1 / (0.5 * math.sqrt(2 * pi)), "0.798")]) and close(2 * pi**2 / 12, pi**2 / 6), says="(b) $$\\text{sinc}(f/\\sqrt n)^n$$. (c) $$e^{-\\pi^2f^2/6}$$ (d) The bell with σ² = 1/12. (e) Only area, mean and variance count. (f) 0.798.")
    old_heat = 1e-6 * 3.16e9
    a(12, _all([(math.sqrt(2 * old_heat), "79"), (math.log(100), "4.6"), (2 * pi * math.sqrt(old_heat / 4.6), "165"), (4 * pi**2 * old_heat / 6400, "19.5"), (math.exp(19.5) / 1e8, "3")]), says="(a) Factor $$e^{-4\\pi^2f^2Dt}$$. (b) Spread √(2Dt). (c) $$2D(t_1+t_2)$$. (d) 79 m. (e) Those longer than about 165 m.")
    y = {0: 1.0, 1: 2.0}
    undone = [sum(-((-0.5) ** n) * y.get(t + n, 0.0) for n in range(1, 40)) for t in range(-6, 3)]
    a(13, 0.5**7 < 0.01 < 0.5**6 and 0.9**44 < 0.01 < 0.9**43 and all(close(v, 1.0 if t == 0 else 0.0, abs_=1e-12) for t, v in zip(range(-6, 3), undone)), says="(b) Subtract half of the recording, T later, add a quarter, 2T later, and so on. (c) 7 and 44 terms. (d) The waves at odd multiples of 1/(2T). (e) Series in *earlier* copies. (f) Look into the future.")

    a("paper, the count", 4 * 32**2 * (2 * 12 * 12) * 2 == 2359296 and 4 * 20**2 * (2 * 8 * 8) * 2 == 409600 and 260 + 1680 + 160 + 2688 + 129 == 4917 and 409600 + 4917 == 414517 and 4 * 20**2 * (4 * 8**3) * 2 + 4917 + 20 == 6558537, says="there are 4,917 left for everything else")
    wave = [3 + 4 * math.cos(2 * pi * k / 16) + 2 * math.cos(6 * pi * k / 16) for k in range(16)]
    through = _circle([z * {0: 0.5, 1: 0.5j, 15: -0.5j}.get(k, 0) for k, z in enumerate(_circle(wave))], back=True)
    a("paper, one layer by hand", all(close(z.real, 1.5 - 2 * math.sin(2 * pi * k / 16), abs_=1e-9) for k, z in enumerate(through)), says="So 1.5 − 2 sin 2πx comes out.")
    a("paper, what came out", _all([(12 * 3600 / 2.195 / 100, "197"), (30000 * 0.005 / 60, "2.5"), (30000 * 2.2 / 3600, "18"), (0.0244 / 0.0108, "2.3"), (0.0259 / 0.0098, "2.6"), (300 / 256, "1.2"), (300 / 8192, "0.04")]), says="= 19,700 flows on")


# ----- 17.7 sampling and aliasing -----


def _rest(f, rate):
    """The slowest frequency that gives the same list, as an arrow."""
    r = f % rate
    return r - rate if r > rate / 2 + 1e-12 else r


def _places(rate, other):
    """How many different places of a cycle are seen with this rate."""
    return rate // math.gcd(rate, other)


@page(S + "sampling-and-aliasing/")
def _(a):
    pi = math.pi
    a("step 1, the table", _all([(4 + math.cos(2 * pi * 1.2), "4.31"), (4 + math.cos(2 * pi * 2.4), "3.19"), (4 + math.cos(2 * pi * 3.6), "3.19"), (4 + math.cos(2 * pi * 4.8), "4.31")]) and close(1 / _rest(1 / 50, 1 / 60), 300), says="It *looks* like one turn in 300 minutes")
    a("step 2, the film", [_rest(f, 24) for f in (22, 24, 26)] == [-2, 0, 2] and close(_rest(1.2, 1), 0.2) and _rest(15, 12) == 3, says="With 24 turns it stands still, and with 26 it turns slowly forwards.")
    built = lambda pairs: sum(math.cos(0.8 * pi * n) * _sinc(0.5 - n) for n in range(1 - pairs, pairs + 1))  # noqa: E731
    a("step 4, more and more looks", _all([(built(1), "0.122"), (built(2), "0.228"), (built(4), "0.352"), (built(10), "0.278"), (built(50), "0.303"), (math.cos(2 * pi * 10 / 50), "0.309")]), says="It comes to the truth, but slowly.")
    a("step 5, straight lines", _all([(100 - 100 * math.cos(pi / 4), "29"), (100 - 100 * math.cos(pi / 10), "5"), (100 - 100 * math.cos(pi / 20), "1")]), says="29 per cent for 4 looks, 5 per cent for 10 and about 1 per cent for 20")
    a("step 6, the bottle and the mean", _all([(1 / math.hypot(1, 2 * pi * 40 / 50), "0.195"), (_sinc(60 / 50), "−0.156")]) and abs(_sinc(1)) < 1e-12 and abs(_sinc(2)) < 1e-12, says="multiplied by sinc(60/50) = −0.156")
    cycles = sorted({300 / k for k in (1, 4, 6, 9, 11, 14)}, reverse=True)
    a("example 1, the old logger", all(rounds_to(abs(1 / _rest(1 / t, 1 / 45)) / 60, w) for t, w in zip(cycles, ("5.0", "1.9", "7.5", "2.1", "2.1", "7.5"))) and all(close(abs(1 / _rest(1 / t, 1 / 60)), 300) for t in cycles) and close(1 / 50 + 14 / 300, 1 / 15) and close(math.sin(1.2 * pi) / (6 * math.sin(0.2 * pi)), -1 / 6), says="The cycle is 50 minutes or 21.4 minutes")
    blades = 4 * 424 / 60
    a("example 2, the rotor", _all([(blades, "28.27"), (_rest(blades, 30), "−1.73"), (_rest(blades, 30) / 4, "−0.433"), (4 / abs(_rest(blades, 30)), "2.3"), (360 * 424 / 1800, "84.8"), (30 * (360 * 424 / 1800 - 90), "−156"), (_sinc(blades / 1000), "0.999"), (_sinc(blades / 60), "0.67"), (_sinc(blades / 30), "0.06"), (2 * blades, "56.5"), (blades / 60, "0.47")]) and close(30 / 4 * 60, 450) and close(4 * 225 / 60, 15), says="*one turn in 2.3 seconds, backwards*")
    a("example 3, the banana", _rest(100, 33) == 1 and _rest(120, 33) == -12 and _rest(100, 34) == -2 and close(60 * _rest(99.9, 33), 54) and close(60 * _rest(100.1, 33), 66) and _all([(_sinc(99.9 / 20), "0.001"), (_sinc(0.06), "0.99"), (2 * math.sin(pi * 0.01), "0.06")]) and [_rest(100, 50), _rest(120, 50), _rest(100, 30), _rest(120, 30)] == [0, 20, 10, 0], says="100 − 3 · 33 = 1.")

    a(1, [_rest(f, 10) for f in (3, 7, 10, 13, 26)] == [3, -3, 0, 3, -4] and all(abs(_rest(f, 10)) == 4 for f in (6, 14, 16, 24, 26)) and _rest(12, 10) == 2, says="(a) 3, −3, 0, 3, −4. (b) 3, 3, 0, 3, 4. (c) The edge. (d) For example 6, 14, 16, 24, 26. (e) 4 and a false 2.")
    one = [f for f in range(1, 75) if abs(_rest(f, 12)) == 2]
    both = [f for f in one if abs(_rest(f, 15)) == 5]
    a(2, one[:8] == [2, 10, 14, 22, 26, 34, 38, 46] and both == [10, 50, 70] and [abs(_rest(f, 11)) for f in (10, 50)] == [1, 5] and [abs(_rest(f, 8)) for f in (10, 50)] == [2, 2], says="(a) 2, 10, 14, 22, 26, 34, 38, 46. (b) 10. (c) 50 = 60 − 10. (d) For example 11.")
    g = lambda t: 2 * _sinc(t) + _sinc(t - 1) + _sinc(t + 1)  # noqa: E731
    a(3, _all([(g(0.5), "1.70"), (g(1.5), "0.34"), (g(10.5), "−0.0006"), (_sinc(10.5), "0.03")]) and all(close(g(t), -2 * math.sin(pi * t) / (pi * t * (t * t - 1))) for t in (0.5, 1.7, 4.2)), says="(a) 1.70 and 0.34; 1.5 and 0.5. (b) 4. (c) as shown. (d) −0.0006 against 0.03; no edge in the transform.")
    tent = lambda f: max(0.0, 1 - abs(f) / 3)  # noqa: E731
    copies = lambda f, rate: sum(tent(f - k * rate) for k in range(-3, 4))  # noqa: E731
    a(4, close(copies(0, 5), 1) and all(close(copies(f, 5), 1 / 3) for f in (2, 2.3, 2.5, 3)) and close(4 * _area(tent, 2.5, 3, 2000), 1 / 6, rel=1e-6) and rounds_to(100 / 6 / 3, "5.6") and close(_area(lambda f: copies(f, 5), 0, 5, 5000), 3, rel=1e-6), says="(a) 6. (b) 1, ⅓, ⅓, ⅓. (c) ⅙, or 5.6 per cent. (d) 1/12.")
    a(5, _all([(10 * math.cos(math.radians(84.3)), "0.99"), (2 * math.cos(math.radians(60)), "1.0")]) and all(close(math.sin(2 * pi * 0.495 * n), (-1) ** (n + 1) * math.sin(0.01 * pi * n), abs_=1e-9) for n in range(1, 60)) and close(math.sin(0.5 * pi), 1), says="(a) A cos φ · (−1)ⁿ. (b) For example 1 and 0°, 2 and 60°, 10 and 84.3°. (c) as shown. (d) 50. (e) Close to the edge one needs very long lists.")

    moon, sun, third = 24 / 12.4206, 2.0, 24 / 23.9345
    late = lambda f: 1 / abs(_rest(9.9156 * f, 1)) * 9.9156  # noqa: E731
    a(6, _all([(moon, "1.932"), (1 / abs(_rest(moon, 1)), "14.8"), (1 / _rest(third, 1), "365"), (late(moon), "62.1"), (late(sun), "58.7"), (9.9156 * moon, "19.1597"), (9.9156 * sun, "19.8312"), (1 / (1 / late(sun) - 1 / late(moon)) / 1000, "1.08")]) and _rest(sun, 1) == 0, says="(a) 1.932; 14.8 days. (b) A constant. (c) 365 days: taken for the seasons. (d) 62.1 and 58.7 days. (e) Three years. (f) The Sun's tide would stand still and look like the height of the sea.")
    rc = lambda f: 1 / math.hypot(1, f / 40)  # noqa: E731
    a(7, close(_rest(40, 44.1), -4.1) and _rest(40, 48) == -8 and close(44.1 - 20, 24.1) and _all([(rc(20), "0.89"), (rc(24.1), "0.86"), (rc(2802.4), "0.014"), (rc(2802.4) ** 3 * 1e6, "3")]) and close(64 * 44.1 - 20, 2802.4), says="(a) 4.1 kHz; 8 kHz. (b) From 24.1 kHz on; to between 20 and 22.05. (c) 0.89 and 0.86. (d) 2,802.4 kHz; 0.014. (e) Filter by program, then keep each 64th value.")
    far = (_rest(0.7, 1), _rest(0.2, 1))
    a(8, _rest(0.75, 1) == -0.25 and close(_rest(0.675, 1), -0.325) and _all([(1 / 0.325, "3.1"), (1 / math.hypot(0.7, 0.2), "1.4"), (1 / math.hypot(*far), "2.8"), (math.degrees(math.atan2(0.2, 0.7)), "16"), (math.degrees(math.atan2(far[1], far[0])), "146")]) and abs(math.cos(pi * 0.75 * 2 / 3)) < 1e-12, says="(a) 0.75; stripes of 4 pixels. (b) To the left, three times as far. (c) 3.1 pixels. (d) Stripes of 2.8 pixels, slanted the other way. (e) cos(πfd); d = ⅔.")
    jaws = lambda speed: _rest(3 * speed / 60, 100)  # noqa: E731
    a(9, jaws(2000) == 0 and close(jaws(1980), -1) and close(60 * jaws(1980) / 3, -20) and abs(jaws(3000)) == 50 and all(abs(sum(cmath.exp(2j * pi * k * m / 3) for k in range(3))) < 1e-12 for m in (1, 2)) and abs(sum(cmath.exp(2j * pi * k * 3 / 3) for k in range(3))) > 2.9, says="(a) 2,000. (b) It turns backwards, 20 turns a minute. (c) Six jaws that stand still. (d) A steady light. (e) They leave 200; three tubes remove both. (f) The hot wire is a slow filter.")
    share = lambda rate: {sum(1 for k in range(rate) if (k * 100 / rate + o / 997) % 1 < 0.2 - 1e-9) for o in range(997)}  # noqa: E731
    a(10, [_places(r, 100) for r in (100, 80, 90, 99)] == [1, 4, 9, 99] and share(80) == {0, 20} and share(90) == {10, 20} and share(99) == {19, 20} and share(100) == {0, 100} and _all([(100 * 19 / 99, "19.2"), (100 * 20 / 99, "20.2"), (math.sqrt(99 * 0.16), "4.0")]), says="(a) 0 or 100 per cent. (b) 4 places; 0 or 25. (c) 9; 11 or 22. (d) 99; 19.2 to 20.2. (e) Rate divided by the largest common divisor of rate and 100. (f) 20 ± 4 per cent.")
    a(11, 216 / 5 == 43.2 and 175 / 4 == 43.75 and 216 / 6 > 175 / 5 and all(close(_rest(f, 43.5), w) for f, w in ((98.1, 11.1), (87.5, 0.5), (108, 21))) and all(close(_rest(f, 56), w) for f, w in ((98.1, -13.9), (87.5, -24.5), (108, -4))) and 216 / 4 < 56 < 175 / 3, says="(a) 216 million. (b) as shown. (c) n = 5; 43.2 to 43.75 million a second. (d) At 11.1 MHz, not swapped; at 13.9 MHz, swapped. (e) A filter for the band.")
    squares = lambda x, r: sum(_sinc(r * (x - n)) ** 2 for n in range(-20000, 20001))  # noqa: E731
    a(12, close(squares(0.3, 1), 1, abs_=1e-4) and close(squares(0.3, 0.5), 2, abs_=1e-4) and close(squares(0.1, 0.25), 4, abs_=4e-4) and rounds_to(math.sqrt(0.5), "0.71") and abs(_area(lambda t: _sinc(t) * _sinc(t - 2), -200, 200, 80000)) < 1e-3, says="(a) as shown. (b) The sum of the squares divided by F. (c) as shown. (d) s everywhere. (e) 0.71 s; four times as often.")
    a(13, close(sum(_sinc(n / 2) for n in range(-20001, 20002) if n), 1, abs_=1e-4) and all(close(math.sqrt(r / (1 - r)), w) for r, w in ((0.5, 1), (0.8, 2), (0.9, 3))) and all(close(sum(_sinc(r * n) ** 2 for n in range(-20000, 20001) if n), (1 - r) / r, abs_=1e-3) for r in (0.5, 0.8, 0.9)), says="(a), (b) as shown. (c) Leibniz's sum. (d) s, 2s, 3s. (e) It cannot be repaired; the values are independent.")

    row = [max(x, y) for x, y in zip([0, 0, 1, 1] * 2, [0, 1, 1, 0] * 2)]
    waves = [z / 4 for z in _circle(row[:4])]
    soft = [(row[n - 1] + 2 * row[n] + row[(n + 1) % 8]) / 4 for n in range(8)]
    a("paper, the row", row == [0, 1, 1, 1] * 2 and row[::2] == [0, 1, 0, 1] and row[1::2] == [1, 1, 1, 1] and soft == [0.5, 0.75, 1, 0.75] * 2, says="The even places give ½, 1, ½, 1 and the odd ones ¾, ¾, ¾, ¾.")
    a("paper, its waves", all(abs(z - w) < 1e-12 for z, w in zip(waves, (0.75, -0.25, -0.25, -0.25))) and all(close(0.75 - 0.25 * math.cos(pi * n / 2), soft[n], abs_=1e-12) for n in range(8)) and abs(_circle([0, 0, 1, 1])[2]) < 1e-12, says="It is the only thing that this filter can leave at this place.")
    a("paper, the edge of the filters", all(rounds_to(math.cos(pi / 4) ** m, w) for m, w in ((1, "0.71"), (2, "0.50"), (4, "0.25"))) and rounds_to((91.31 - 89.20) / (100 - 89.20), "0.2") and rounds_to(100 - 91.31, "8.7") and rounds_to(100 - 89.20, "10.8"), says="So a fifth of the disagreement is gone")


# ----- 17.8 the discrete and the fast Fourier transform -----


def _dft(x):
    """The drawers of a list, wave by wave."""
    n = len(x)
    return [sum(v * cmath.exp(-2j * math.pi * (k * m % n) / n) for m, v in enumerate(x)) for k in range(n)]


def _halved(x):
    """The drawers of a list, by sharing it into even and odd places."""
    n = len(x)
    if n == 1:
        return list(x)
    even, odd = _halved(x[0::2]), _halved(x[1::2])
    turned = [cmath.exp(-2j * math.pi * k / n) * odd[k] for k in range(n // 2)]
    return [e + t for e, t in zip(even, turned)] + [e - t for e, t in zip(even, turned)]


def _near(x, y, tol=1e-9):
    """Two lists of complex numbers agree place by place."""
    return len(x) == len(y) and all(abs(a - b) <= tol for a, b in zip(x, y))


def _order(n):
    """The places in the order in which the fast way needs them."""
    return [0] if n == 1 else [2 * k for k in _order(n // 2)] + [2 * k + 1 for k in _order(n // 2)]


def _cost(n):
    """Products of the fast way."""
    return 0 if n == 1 else 2 * _cost(n // 2) + n // 2


@page(S + "the-discrete-and-the-fast-fourier-transform/")
def _(a):
    pi = math.pi
    noise = [math.sin(3.7 * n * n + n) for n in range(64)]
    a("the problem, the work", 64 * 64 * 250000 == 1_024_000_000 and _cost(64) * 250000 == 48_000_000, says="the chip gets by with 48 million")
    isle = _dft([20, 50, 90, 40])
    a("step 2, the island", _near(isle, [200, -70 - 10j, 20, -70 + 10j]) and _all([(2 * abs(isle[1]) / 4, "35.4"), (math.degrees(cmath.phase(isle[1])), "−171.9"), (171.87 / 90, "1.91"), (50 + 35.355 * math.cos(math.radians(90 - 171.87)) - 5, "50")]), says="at 1.91 seasons after winter")
    a("step 3, the energy", close(sum(abs(z) ** 2 for z in isle), 50400) and 4 * (400 + 2500 + 8100 + 1600) == 50400 and close(sum(abs(z) ** 2 for z in _dft(noise)), 64 * sum(v * v for v in noise)), says="40,000 + 5,000 + 400 + 5,000 = 50,400")
    tone = [math.cos(2 * pi * 3.5 * n / 32) for n in range(32)]
    gate = [(1 - math.cos(2 * pi * n / 32)) / 2 for n in range(32)]
    hard = [2 * abs(z) / 32 for z in _dft(tone)]
    soft = [4 * abs(z) / 32 for z in _dft([v * g for v, g in zip(tone, gate)])]
    whole = [4 * abs(z) / 32 for z in _dft([math.cos(2 * pi * 3 * n / 32) * g for n, g in enumerate(gate)])]
    a("step 5, the leak", _all([(hard[k], w) for k, w in ((2, "0.17"), (3, "0.60"), (4, "0.67"), (5, "0.25"), (6, "0.16"), (8, "0.10"))]) and _all([(soft[k], w) for k, w in ((2, "0.17"), (3, "0.85"), (4, "0.85"), (5, "0.17"), (6, "0.02"), (8, "0.00"))]) and _all([(_sinc(0.5), "0.64"), (-_sinc(1.5), "0.21"), (_sinc(2.5), "0.13"), (-_sinc(3.5), "0.09")]) and all(close(whole[k], w) for k, w in ((2, 0.5), (3, 1), (4, 0.5))) and max(whole[5:17]) < 1e-12, says="with it three: ½, 1, ½")
    a("step 6 and 7, sharing", _near(_dft(noise), _halved(noise), 1e-10) and _cost(64) == 192 and _cost(1024) == 5120 and _all([(64 * 64 / 192, "21"), (1024 ** 2 / 5120, "205"), (2 ** 40 / _cost(2 ** 20) / 1000, "105"), (2 ** 40 / _cost(2 ** 20) / 3600, "29")]) and _order(8) == [0, 4, 2, 6, 1, 5, 3, 7], says="*What takes a second would have taken 29 hours.*")
    detour = 3 * 2 ** 23 * 24 + 2 ** 24
    a("step 8, the cathedral", 2 ** 23 < 8_640_000 + 528_000 - 1 < 2 ** 24 and _all([(8_640_000 * 528_000 / 1e12, "4.6"), (detour / 1e6, "621"), (2 ** 23 * 24 / 1e6, "201"), (8_640_000 * 528_000 / detour / 100, "73"), (8_640_000 * 528_000 / 1e9 / 3600, "1.27"), (detour / 1e9, "0.6")]), says="*That is 7,300 times less.*")
    near = lambda d, n: abs(sum(cmath.exp(2j * pi * d * m / n) for m in range(n))) / n  # noqa: E731
    bend = lambda d: 1 / (2 * d) - (1 / (d + 1) + 1 / (d - 1)) / 4  # noqa: E731
    a("the leak and the window as formulas", all(close(near(d, 32), abs(math.sin(pi * d) / (32 * math.sin(pi * d / 32)))) and close(near(d, 32), abs(_sinc(d)), rel=0.02) for d in (0.5, 1.5, 2.7)) and all(close(bend(d), -1 / (2 * d * (d * d - 1))) for d in (2.5, 6.5, 12.5)), says="The bend of 1/d falls like 1/d³.")

    legs = [10, 38, 60, 38, 10, 30, 44, 30]
    z = _dft(legs)
    push = lambda n: 32.5 + 6.83 * math.sin(pi * n / 4) - 21 * math.cos(pi * n / 2) - 1.17 * math.sin(3 * pi * n / 4) - 1.5 * (-1) ** n  # noqa: E731
    a("example 1, the legs", _near(z, [260, -27.314j, -84, 4.686j, -12, -4.686j, -84, 27.314j], 1e-3) and all(close(push(n), legs[n], abs_=0.02) for n in range(8)) and _all([(2 * abs(z[1]) / 8, "6.83"), (2 * abs(z[3]) / 8, "1.17"), (32.5 * 3 * pi, "306"), (100 * 136 / 240, "57"), (16 / math.sqrt(2), "11.31")]), says="that is 57 to 43 per cent")
    x, h = _dft([2, 1, 0, 0]), _dft([4, 3, 0, 0])
    y = [p * q for p, q in zip(x, h)]
    a("example 2, twelve times thirty-four", _near(x, [3, 2 - 1j, 1, 2 + 1j]) and _near(h, [7, 4 - 3j, 1, 4 + 3j]) and _near(y, [21, 5 - 10j, 1, 5 + 10j]) and _circle([2, 1, 0, 0]) is not None and [round((sum(y[k] * cmath.exp(2j * pi * k * n / 4) for k in range(4)) / 4).real) for n in range(4)] == [8, 10, 3, 0] and 8 + 100 + 300 == 12 * 34 and 11 + 100 == 111, says="8 + 100 + 300 = 408")
    heard = lambda v, start, long: abs(sum(cmath.exp(1j * pi * (g - v) * long + 2j * pi * g * start) * _sinc((g - v) * long) for g in (219, 220.5)))  # noqa: E731
    tops = lambda start, long: [v / 100 for v in range(21700, 22300) if heard(v / 100, start, long) > max(0.5, heard((v - 1) / 100, start, long), heard((v + 1) / 100, start, long))]  # noqa: E731
    a("example 3, the bell", _all([(v, w) for v, w in zip(tops(0, 0.5), ("218.5", "221.0"))]) and len(tops(0, 0.5)) == 2 and len(tops(0.3, 0.5)) == 1 and abs(tops(0.3, 0.5)[0] - 219.7) < 0.06 and all(heard(k / 2, 0, 2) < 1e-9 for k in range(430, 450) if k not in (438, 441)) and rounds_to(2000 / 262144, "0.008"), says="with two clear summits at 218.5 and 221.0")

    a(1, _near(_dft([5, 2, 1, 2]), [10, 4, 2, 4]) and _near(_dft([1, -1, 1, -1]), [0, 0, 4, 0]) and _near(_dft([0, 0, 1, 0]), [1, -1, 1, -1]) and _near(_dft([0, 1, 0, -1]), [0, -2j, 0, 2j]), says="(a) (10, 4, 2, 4). (b) (0, 0, 4, 0). (c) (1, −1, 1, −1). (d) (0, −2i, 0, 2i). (e) The single 1 in (c); (a) is symmetric.")
    a(2, _all([(4096 / 44100, "0.0929"), (44100 / 4096, "10.77"), (440 * 4096 / 44100, "40.87"), (65536 / 44100, "1.49")]) and 4055 - 4096 == -41 and _cost(65536) == 524288, says="(a) 0.093 s and 10.77 Hz. (b) 41. (c) The mirror image of the same tone. (d) 44,100; 65,536. (e) 524,288.")
    a(3, 256 ** 2 == 65536 and _cost(256) == 1024 and 65536 / 1024 == 64 and _all([(8 * _cost(2 ** 23) / _cost(2 ** 20), "74"), (2 ** 46 / _cost(2 ** 23) / 1000, "729"), (729.4 * 73.6 / 3600, "14.9")]) and 5 * 1024 == _cost(1024) and close(_cost(2048) / _cost(1024), 2.2), says="(a) 65,536 and 1,024. (b) 74 ms. (c) About 15 hours. (d) Five. (e) 2.2.")
    four = [10, -2 + 2j, -2, -2 - 2j]
    a(4, _near(_dft([1, 2, 3, 4]), four) and _near(_dft([4, 1, 2, 3]), [10, 2 + 2j, 2, 2 - 2j]) and _near(_dft([1, 4, 3, 2]), [10, -2 - 2j, -2, -2 + 2j]) and _near(_dft([1, 2, 3, 4] * 2), [20, 0, -4 + 4j, 0, -4, 0, -4 - 4j, 0]) and _near(_dft([1, 0, 2, 0, 3, 0, 4, 0]), four * 2) and _near(_dft([0, 1, 3, 2]), [6, -3 + 1j, 0, -3 - 1j]) and _near([four[k] / 2 - (four[k - 1] + four[(k + 1) % 4]) / 4 for k in range(4)], [6, -3 + 1j, 0, -3 - 1j]), says="(a) (10, 2 + 2i, 2, 2 − 2i). (b) (10, −2 − 2i, −2, −2 + 2i). (c) (20, 0, −4 + 4i, 0, −4, 0, −4 − 4i, 0). (d) The four drawers, twice. (e) (6, −3 + i, 0, −3 − i).")
    a(5, _order(16) == [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15] and _order(16)[13] == 11 and [n for n in range(16) if _order(16)[n] == n] == [0, 6, 9, 15] and all(_order(16)[_order(16)[n]] == n for n in range(16)) and sum(1 for n, v in enumerate(_order(1024)) if n == v) == 32, says="(a) 0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15. (b) 13. (c) 0, 6, 9, 15; six pairs. (d) Reading backwards twice changes nothing. (e) 32.")
    keys = (697, 770, 852, 941, 1209, 1336, 1477)
    off = lambda n: max(abs(n * f / 8000 - round(n * f / 8000)) for f in keys)  # noqa: E731
    ring = [math.cos(2 * pi * 770 * n / 8000 + 0.4) + math.cos(2 * pi * 1336 * n / 8000 + 1.9) for n in range(205)]
    ear = lambda k: 2 * abs(sum(v * cmath.exp(-2j * pi * k * n / 205) for n, v in enumerate(ring))) / 205  # noqa: E731
    a(6, _all([(205 * f / 8000, w) for f, w in zip(keys, ("17.86", "19.73", "21.83", "24.11", "30.98", "34.24", "37.85"))]) and _all([(8000 / 205, "39.0"), (205 / 8, "25.6"), (off(205), "0.27"), (_sinc(0.26875), "0.885"), (_sinc(0.475), "0.67"), (200 * 941 / 8000, "23.53"), (200 * 697 / 8000, "17.43")]) and min(range(200, 212), key=off) == 205 and _all([(ear(k), w) for k, w in ((18, "0.15"), (20, "0.87"), (22, "0.09"), (24, "0.04"), (31, "0.04"), (34, "0.89"), (38, "0.07"))]) and 7 * 205 == 1435, says="(a) 25.6 ms and 39 Hz. (b) See the table; 770 Hz, 0.885 are left. (c) 697 and 941 fall between the drawers, and only two thirds are left. (d) The key 5. (e) No waiting, no storing, and a length that suits the tones.")
    part = 0.957 / (0.167 + 0.957)
    walk = [math.cos(2 * pi * 1.9 * n / 50 + 0.7) for n in range(128)]
    shaken = [2 * abs(v) / 128 for v in _dft(walk)[:7]]
    a(7, _all([(60 * 50 / 128, "23.4"), (60 * 50 / 512, "5.9"), (part, "0.851"), ((4 + part) / 2.56, "1.895"), (60 * (4 + part) / 2.56, "113.7"), (shaken[4], "0.167"), (shaken[5], "0.957")]) and all(close(_sinc(d) / _sinc(1 - d), (1 - d) / d) for d in (0.2, 0.5, 0.9)), says="(a) 23.4 steps, no. (b) 5.9 steps, but ten seconds late. (c) The sines are equal. (d) About 114 steps a minute. (e) The swing of the arm, half as fast as the steps.")
    length = 2 ** 20 - 527_999
    piece = 2 * _cost(2 ** 20) + 2 ** 20
    small = 2 * _cost(1024) + 1100 * 1024
    a(8, length == 520_577 and math.ceil(8_640_000 / length) == 17 and _all([(piece / 1e6, "22.0"), ((17 * piece + _cost(2 ** 20)) / 1e6, "385"), (length / 48000, "10.8"), (100 * small / 1e6, "114"), (48000 * 528000 / 1e8, "253"), (48000 * 528000 / (100 * small) / 10, "22")]) and small == 1_136_640 and 528_000 // 480 == 1100 and 480 + 480 - 1 == 959, says="(a) It adds; L + 527,999. (b) 520,577 values, 17 pieces, 385 million. (c) 10.8 s. (d) 114 million a second. (e) 220 times fewer; the sum is made in the drawers.")
    kept = [v if k % 2 == 0 else 0 for k, v in enumerate(_dft(noise))]
    again = [sum(v * cmath.exp(2j * pi * k * n / 64) for k, v in enumerate(kept)) / 64 for n in range(64)]
    a(9, 512 * _cost(256) == 524288 and 65536 ** 2 == 8192 * 524288 and _near(again, [(noise[n] + noise[(n + 32) % 64]) / 2 for n in range(64)]) and close(0.9 * 5 + 0.2 * 3, 5.1) and close(0.3 * 5 + 0.8 * 3, 3.9) and close(0.9 * 0.8 - 0.2 * 0.3, 0.66) and rounds_to(1000 / 65536, "0.015"), says="(a) 524,288 against 4.3 · 10⁹. (b) The mean of the list and the list moved by half. (c) Two knees, one over the other. (d) p = 5, q = 3. (e) Stripes over the whole picture.")
    hall = _dft([1] + [0] * 7 + [0.5] + [0] * 55)
    a(10, _near([hall[0], hall[4], hall[8]], [1.5, 0.5, 1.5]) and close(sum(hall).real / 64, 1) and close(3e8 * 0.4e-6, 120) and close(20 * 0.4, 8) and close(1e6 / 3.2, 312500) and close(3e8 * 0.8e-6, 240) and 16 / 80 == 0.2 and _near(_dft([noise[n] + noise[n - 8] / 2 for n in range(64)]), [p * q for p, q in zip(_dft(noise), hall)], 1e-10), says="(a) 120 m, 8 looks, 312.5 kHz. (b) So that the echo becomes a convolution on the circle. (c) 1.5, 0.5 and 1.5. (d) Divide; for a full echo some voices are lost. (e) 240 m, for a fifth of the time.")
    plus, minus = [legs[n] + legs[n + 4] for n in range(4)], [legs[n] - legs[n + 4] for n in range(4)]
    a(11, plus == [20, 68, 104, 68] and minus == [0, 8, 16, 8] and _near(_dft(plus), z[0::2]) and _near(_dft([d * cmath.exp(-2j * pi * n / 8) for n, d in enumerate(minus)]), z[1::2]) and rounds_to(-z[1].imag, "27.3"), says="(a), (b) Take the terms n and n + N/2 together. (c) −84 and −27.3i. (d) Only even drawers; only odd drawers. (e) The same number; the drawers come out in backward order.")
    a(12, 10 ** 12 / 1e9 == 1000 and 2 ** 18 < 499_999 < 2 ** 19 and _all([((3 * _cost(2 ** 19) + 2 ** 19) / 1e6, "15.5"), (3 * _cost(2 ** 19) / 1e6, "14.9"), (250_000 * 9999 ** 2 / 1e13, "2.5"), (166_667 * 10 ** 12 / 1e17, "1.7")]) and len(str(250_000 * 9999 ** 2)) == 14 and len(str(166_667 * 10 ** 12)) == 18, says="(a) 17 minutes. (b) 524,288 places, 15.5 million products. (c) $$2.5\\cdot10^{13}$$; yes, with two digits in reserve. (d) The columns would need 18 digits. (e) Compare remainders.")
    twice = _dft(_dft(noise))
    comb = [1 if n % 4 == 0 else 0 for n in range(16)]
    a(13, _near(twice, [64 * noise[-n % 64] for n in range(64)], 1e-8) and _near(_dft([1, 0, 1, 0]), [2, 0, 2, 0]) and _near(_dft([1, -1, -1, -1]), [-2, 2, 2, 2]) and _near(_dft([0, 1, 0, -1]), [0, -2j, 0, 2j]) and _near(_dft(comb), [4 * v for v in comb]), says="(a) The factor N comes from (2), the mirror from the sign. (b) N² times the list; ±√N and ±i√N. (c) 2 and −2. (d) (0, 1, 0, −1). (e) Four times the same comb.")

    n, d = 512, 768
    look, table, waves, rest = 2 * n * n * d + 4 * n * d * d, n * n * d + n * d * d, n * d * math.log2(n * d), 8 * n * d * d
    a("paper, the counts", _all([(look / 1e6, "1,611"), (table / 1e6, "503"), (waves / 1e6, "7.3"), (look / waves / 10, "22"), (rest / 1e6, "2,416"), (24 * rest / 1e9, "58.0"), (24 * (rest + look) / 1e9, "96.6"), (24 * (rest + table) / 1e9, "70.1"), (24 * (rest + waves) / 1e9, "58.2"), (24 * look / 1e9, "38.7"), (24 * table / 1e9, "12.1"), (table / waves, "69")]), says="It is 220 times less than the first.")
    a("paper, the times", _all([(305 / 169, "1.8"), (305 / 162, "1.9"), ((305 - 169) / (305 - 162), "0.95"), (100 * (1 - 169 / 305), "45"), (36 / 11, "3.3"), (100 * 76.7 / 83.3, "92"), (100 * 80.6 / 83.3, "97")]), says="(305 − 169)/(305 − 162) = 0.95")
    mirrored = lambda s, t: len({min((p, q), (-p % s, -q % t)) for p in range(s) for q in range(t)})  # noqa: E731
    a("paper, what is left", mirrored(8, 6) == 26 and mirrored(512, 768) == 196610 and n * d == 393216 and 257 * 385 == 98945 and rounds_to(math.sqrt(393216 / 2) / 10, "44"), says="only 196,610 independent ones remain")


# ----- 17 mixed practice -----


def _even_steps(step, count):
    """How long the sum of `count` unit arrows is when each has turned by `step` of a turn more than the one before."""
    return abs(sum(cmath.exp(2j * math.pi * step * n) for n in range(count)))


def _tips(big, small, there, back, steps=20000):
    """How often the curve big e^(i there t) + small e^(-i back t) is farthest from the middle in 2 pi."""
    size = [abs(big * cmath.exp(2j * math.pi * there * k / steps) + small * cmath.exp(-2j * math.pi * back * k / steps)) for k in range(steps)]
    return sum(1 for k in range(steps) if size[k] >= size[k - 1] and size[k] > size[(k + 1) % steps])


def _round_about(z, curve):
    """How often a closed row of points runs round z, against the clock."""
    return round(sum(cmath.phase((b - z) / (a - z)) for a, b in zip(curve, curve[1:] + curve[:1])) / (2 * math.pi))


@page(S + "mixed-practice/")
def _(a):
    root, ln, exp, pi, sin, cos = math.sqrt, math.log, math.exp, math.pi, math.sin, math.cos
    deg = math.degrees
    turn = lambda x: cmath.exp(2j * pi * x)  # noqa: E731

    # 1 the shortest way, tested the long way
    f = lambda t: 3 + 2 * cos(4 * t) - sin(9 * t)  # noqa: E731
    seven = _area(lambda t: f(t) * cos(7 * t), 0, 2 * pi, 4000), _area(lambda t: f(t) * sin(7 * t), 0, 2 * pi, 4000)
    a(1, abs(seven[0]) + abs(seven[1]) < 1e-9 and close(8 / pi**2 * sum(1 / n**2 for n in range(1, 200001, 2)), 1, rel=1e-5) and close(root(25 + 144), 13) and close(_rest(70, 50), 20) and _near(_dft([1] * 8), [8] + [0] * 7), says="(a) 0. (b) 5. (c) 1. (d) 13. (e) 20 Hz. (f) 8, then seven zeros. (g) 0.3. (h) It cannot be right for a real function.")
    # 2 six pictures: widths, ripples, zeros
    two = lambda x: exp(-pi * ((x - 1.5) / 0.8) ** 2) + exp(-pi * ((x + 1.5) / 0.8) ** 2)  # noqa: E731
    a(2, close(1 / 0.8, 1.25) and rounds_to(1 / 2.6, "0.38") and abs(_hat(two, 1 / 6, -6, 6)) < 1e-6 and abs(_hat(two, 1 / 3, -6, 6)) > 1 and abs(_sinc(1.8 / 1.8)) < 1e-12, says="(a) A5, B3, C1, D6, E2, F4. (b) Picture 2. (c) The width of one hump; the length of the row.")
    # 3 the dead cylinder
    a(3, close(3000 / 60 * 2, 100) and _near(_dft([1, 1, 1, 1]), [4, 0, 0, 0]) and _near(_dft([1, 1, 1, 0]), [3, -1j, 1, 1j]) and _near(_dft([0, 1, 0, 1]), [2, 0, -2, 0]) and _alike([abs(v) for v in _dft([1, 1, 1, 0.8])], [3.8, 0.2, 0.2, 0.2]), says="(a) 0.04 s; 100 Hz. (b) 4, 0, 0, 0 and 3, −i, 1, i. (c) 25, 50, 75 Hz and so on; a quarter of the old tone. (d) The fault is one single bang. (e) 50 Hz, clean. (f) Yes, 0.2 against 4 where nothing should be.")
    # 4 the planet of 55 Cancri
    star, slow = 1.00274, 1 / 2.817
    family = sorted([star - slow, star + slow, 2 * star - slow, 2 * star + slow])
    a(4, all(rounds_to(1 / v, s) for v, s in zip(family, ("1.544", "0.7365", "0.6059", "0.4236"))) and close(_rest(family[1], star), slow, rel=1e-9) and rounds_to(360 / (2.817 * 24) * 6, "32") and rounds_to(360 / (0.7365 * 24) * 6, "122") and rounds_to((0.7365 / 2.817) ** (2 / 3), "0.41") and rounds_to(0.0044 / 0.0154, "0.29") and rounds_to(0.0044 / 0.0376, "0.12"), says="(a) Periods of 1.544, 0.7365, 0.6059 and 0.4236 days. (b) One whole turn more. (c) 32° against 122° in six hours. (d) 0.41 of the old distance. (e) 29 per cent instead of 12.")
    # 5 the microphone and the table
    late = lambda high: (root(0.25 + (0.4 + high) ** 2) - root(0.25 + (0.4 - high) ** 2)) / 343  # noqa: E731
    mic = lambda v, r=0.8: abs(1 + r * turn(-v * late(0.3)))  # noqa: E731
    a(5, rounds_to(late(0.3) * 343, "0.35") and rounds_to(late(0.3) * 1000, "1.02") and close(mic(0.5 / late(0.3)), 0.2) and close(mic(1 / late(0.3)), 1.8) and rounds_to(20 * math.log10(9), "19") and all(abs((k + 0.5) / late(0.3) - v) < 3 for k, v in enumerate((490, 1470, 2450))) and abs(0.5 / late(0.01) - 13700) < 50 and rounds_to(20 * math.log10(1.2 / 0.8), "3.5"), says="(a) 35 cm, 1.02 ms. (b) 490, 1,470 and 2,450 Hz; 0.2 against 1.8, 19 dB. (c) The noise grows too, and the holes move with the mouth. (d) First hole at 13,700 Hz. (e) A weaker copy (cloth, or close to the mouth), or a shorter delay.")
    # 6 three visits to the well
    high = [4.2, 5.4, 3.9]
    d = _dft(high)
    size, when = 2 * abs(d[1]) / 3, -deg(cmath.phase(d[1]))
    a(6, close(d[0].real / 3, 4.5) and rounds_to(size, "0.92") and rounds_to(when, "109") and rounds_to(when / 30, "3.6") and rounds_to(4.5 - size, "3.58") and rounds_to(deg(math.acos(0.8 / size)), "29") and all(close(4.5 + size * cos(math.radians(120 * k - when)), h, rel=1e-9) for k, h in enumerate(high)), says="(a) 4.5 m, 0.92 m, second half of April. (b) 3.58 m in the second half of October; yes, for nearly two months. (c) With three free numbers it had to fit. (d) Into the yearly wave; into the mean. (e) Six.")
    # 7 the fork in the watch
    good = 1 / (pi * 0.583)
    both = 1 / (1 / 0.583 + 1 / 0.097)
    leak = 1 / (pi * both)
    month = lambda w: w / 2 * math.tan(math.radians(5)) / 32768 * 30 * 86400  # noqa: E731
    a(7, rounds_to(good, "0.55") and rounds_to(good / 32768 * 1e6, "17") and rounds_to(both, "0.083") and rounds_to(leak, "3.8") and rounds_to(10 / (30 * 86400) * 1e6, "3.9") and rounds_to(month(good), "1.9") and rounds_to(month(leak), "13") and rounds_to(leak / good, "7.0"), says="(a) 0.55 Hz, 17 millionths. (b) 0.083 s, 3.8 Hz; here the widths themselves add. (c) About 2 s. (d) 3.9 millionths; the circuit holds the middle. (e) About 2 and 13 seconds a month.")
    # 8 the cheap lamp
    volt = lambda t, third=0.0: 325 * cos(t) - third * cos(3 * t)  # noqa: E731
    amp = lambda t: 0.060 * cos(t) - 0.045 * cos(3 * t) + 0.030 * cos(5 * t)  # noqa: E731
    mean = lambda g: _area(g, 0, 2 * pi, 2000) / (2 * pi)  # noqa: E731
    rms = root(mean(lambda t: amp(t) ** 2))
    a(8, close(mean(lambda t: volt(t) * amp(t)), 9.75, rel=1e-9) and rounds_to(rms, "0.0571") and rounds_to(325 / root(2) * rms, "13.1") and rounds_to(9.75 / (325 / root(2) * rms), "0.74") and rounds_to(rms**2 * 2 / 0.0036, "1.8") and close(mean(lambda t: volt(t, 10) * amp(t)), 9.975, rel=1e-9), says="(a) 9.75 W. (b) 0.0571 A. (c) Both: 9.75 W of power, but wires for 13.1. (d) 1.8 times. (e) 9.98 W.")
    # 9 the ferry
    lift = lambda long, wave: _area(lambda x: cos(2 * pi * x / wave), -long / 2, long / 2, 2000) / long  # noqa: E731
    a(9, rounds_to(1.56 * 64, "100") and close(1.56 * 25, 39) and rounds_to(lift(25, 100), "0.90") and rounds_to(lift(25, 39), "0.45") and rounds_to(lift(125, 100), "-0.18") and rounds_to(lift(125, 39), "-0.06") and close(lift(25, 39), _sinc(25 / 39), rel=1e-5) and rounds_to(1 / 0.275, "3.6") and close(1 / (0.15 - 1 / 8), 40) and close((0.2 - 1 / 8) * 100, 7.5), says="(a) sinc(L/λ). (b) 90 and 18 cm; 45 and 6 cm. (c) Down while the crest is at the middle. (d) 3.6 s; 40 s; 7.5 m/s. (e) In the middle. (f) Depth, the ship's own swing, the shape of the hull.")
    # 10 the melt water
    lag = lambda hours, days: 360 * hours / (24 * days) % 360  # noqa: E731
    lake = lambda v, T: -deg(cmath.phase(1 / (1 + 2j * pi * v * T)))  # noqa: E731
    a(10, close(lag(33, 5), 99) and close(lag(33, 3), 165) and close(lag(33, 1), 135) and close(lag(9, 5), 27) and close(lag(9, 3), 45) and close(lag(9, 1), 135) and all(lake(v, T) < 90 for v in (0.2, 1, 5) for T in (0.5, 3, 40)), says="(a) 33, 57, … hours. (b) No. (c) 33 hours. (d) A straight line through zero. (e) One lake stays below 90°.")
    # 11 the voice with helium
    a(11, _alike([500 * 1.7, 1500 * 1.7, 2500 * 1.7], [850, 2550, 4250]) and round(500 / 120) == 4 and round(850 / 120) == 7 and close(120 * 1.7, 204), says="(a) Pushes ∗ ring; lines times an envelope. (b) The tube; 850, 2,550, 4,250 Hz. (c) No; the lines stay 120 Hz apart. (d) By the distance of the lines, 120 against 204 Hz. (e) Pull the envelope together, leave the lines.")
    # 12 the year with 364 days
    week = lambda period: abs(sum(turn(k / period) for k in range(7))) / 7  # noqa: E731
    row = [cos(2 * pi * k / 7) for k in range(364)]
    alone = _dft(row)
    a(12, rounds_to(365 / 7, "52.14") and all(rounds_to(_sinc(365 / 7 - k), s) for k, s in ((51, "-0.12"), (52, "0.97"), (53, "0.16"))) and close(abs(alone[52]), 182, rel=1e-9) and max(abs(v) for k, v in enumerate(alone[:183]) if k != 52) < 1e-6 and all(week(7 / n) < 1e-12 for n in (1, 2, 3)) and rounds_to(week(30), "0.91") and rounds_to(week(14), "0.64") and rounds_to(week(10), "0.37"), says="(a) 52.14 and 52. (b) −0.12, 0.97, 0.16; with 364 it fits. (c) It misses a whole number by only 0.003. (d) All three become 0; 0.91, 0.64, 0.37. (e) Different weekdays; compare with 364 days earlier.")
    # 13 true or false: the odd cases
    song = [3, 1, 4, 1, 5, 9, 2, 6]
    a(13, close(mean(lambda t: (2 * cos(t)) ** 2) / mean(lambda t: cos(t) ** 2), 4) and _alike([abs(v) for v in _dft(song)], [abs(v) for v in _dft(song[::-1])]) and abs(_sinc(1000.5)) > 0 and _near(_halved(song), _dft(song)) and close(mean(lambda t: cos(t) ** 2 * cos(2 * t)), 0.25), says="(a) False. (b) False. (c) False. (d) True, with two conditions. (e) False. (f) False. (g) It depends. (h) False.")
    # 14 two channels in one radio
    left = lambda p: ((1 + cos(p)) / 2, (1 - cos(p)) / 2)  # noqa: E731
    own, other = left(pi / 6)
    a(14, close(38 - 15, 23) and close(38 + 15, 53) and rounds_to(own, "0.933") and rounds_to(other, "0.067") and rounds_to(20 * math.log10(own / other), "23") and close(15**3 / 3, 1125) and close((53**3 - 23**3) / 3, 45570) and 40 < 45570 / 1125 < 41, says="(a) 0–15, 19, 23–53. (b) L + R. (c) Move by 38 again, filter, add and subtract. (d) (L − R) cos φ; 7 per cent, 23 dB weaker. (e) At 19 it stands alone. (f) About 40 times; it goes over to one channel.")
    # 15 the answer of the brain
    a(15, close(50 / root(400), 2.5) and close((50 / 1) ** 2, 2500) and close(_even_steps(25, 400), 400) and rounds_to(50 / 2.1, "23.81") and max(_even_steps(50 / 2.1, n) for n in range(1, 401)) < 1 / sin(pi * (50 / 2.1 - 23)) < 1.78 and rounds_to(10 * 1.78 / 400, "0.044") and rounds_to(2500 / 2.1 / 60, "20") and rounds_to(exp(-2 * pi**2 * 25 * 1e-4), "0.95") and rounds_to(exp(-2 * pi**2 * 400 * 1e-4), "0.45"), says="(a) 2.5 µV; 2,500. (b) It stays at 10 µV. (c) By 23.81 turns; at most 0.044 µV. (d) 20 minutes. (e) Lower and wider; 0.95 and 0.45.")
    # 16 which disc
    ray = lambda m, pitch, wave=0.65: deg(math.asin(m * wave / pitch))  # noqa: E731
    a(16, rounds_to(ray(1, 1.6), "24") and rounds_to(ray(2, 1.6), "54") and 3 * 0.65 / 1.6 > 1 and rounds_to(ray(1, 0.74), "61") and 2 * 0.65 / 0.74 > 1 and 0.65 / 0.32 > 1 and rounds_to(ray(1, 0.74, 0.45), "37") and abs(1000 / 0.74 - 1350) < 2 and rounds_to(650 / 1350, "0.5") and rounds_to(math.tan(math.radians(ray(1, 1.6))), "0.44"), says="(a) sin θ = mλ/d. (b) 24° and 54°; 61°; none. (c) sin θ would have to be more than 1. (d) About 1,350; 0.5 nm. (e) From the distance of the first spot, d = λ/sin θ.")
    # 17 the loudspeaker with a hole
    low = lambda u: 1 / (1 + 1j * u) ** 2  # noqa: E731
    top = lambda u: (1j * u) ** 2 / (1 + 1j * u) ** 2  # noqa: E731
    behind = turn(-0.03 / 343 * 2500)
    a(17, close(abs(low(1)), 0.5) and close(abs(top(1)), 0.5) and abs(low(1) + top(1)) < 1e-12 and all(close(abs(low(u) - top(u)), 1) for u in (0.1, 0.7, 1, 3, 20)) and rounds_to(0.25 / root(1 + 1 / 16), "0.24") and rounds_to(abs(top(0.25)), "0.06") and rounds_to(abs(low(1) - top(1) * behind), "0.77") and rounds_to(-20 * math.log10(abs(low(1) - top(1) * behind)), "2.2"), says="(a) ½ and ½, opposite. (b) (1 − u²)/(1 + iu)²; 0. (c) 1 everywhere. (d) 0.24 against 0.06. (e) 0.77, 2.2 dB less.")
    # 18 the toy with the gears
    pts = [5 * turn(k / 360) + 2 * turn(-4 * k / 360) for k in range(360)]
    signed = sum((p.conjugate() * q).imag for p, q in zip(pts, pts[1:] + pts[:1])) / 2
    grid = [_round_about(complex(-7 + 0.2 * i + 0.013, -7 + 0.2 * j + 0.017), pts) for i in range(71) for j in range(71)]
    plus, minus = grid.count(1) * 0.04, grid.count(-1) * 0.04
    a(18, close(max(abs(p) for p in pts), 7) and close(min(abs(p) for p in pts), 3, rel=1e-3) and _tips(5, 2, 1, 4) == 5 and rounds_to(9 * pi, "28.3") and close(signed, 9 * pi, rel=1e-2) and abs(plus - 36.4) < 0.5 and abs(minus - 8.1) < 0.5 and close(4 * 1.25, 5) and _tips(5, 2, 3, 5) == 8 and close(60 / 36, 5 / 3), says="(a) 7 and 3. (b) Five. (c) Both are right; the formula counts the loops as minus. (d) 1.25. (e) 8 tips after 3 rounds.")
    # 19 pass the parcel
    p, seen = [1.0] + [0.0] * 7, {}
    for s in range(1, 26):
        p = [(p[i] + p[i - 1] + p[(i + 1) % 8]) / 3 for i in range(8)]
        seen[s] = max(abs(v * 8 - 1) for v in p)
        if s == 2:
            back = p[0]
        if s == 10:
            ten = p
    step = lambda k, n: (1 + 2 * cos(2 * pi * k / n)) / 3  # noqa: E731
    a(19, all(rounds_to(step(k, 8), s) for k, s in ((1, "0.805"), (2, "0.333"), (3, "-0.138"), (4, "-0.333"))) and rounds_to(ten[0], "0.153") and rounds_to(ten[4], "0.097") and close(back, 1 / 3) and seen[25] < 0.01 < seen[24] and rounds_to(ln(200) / -ln(step(1, 8)), "24.4") and rounds_to(ln(200) / -ln(step(1, 16)), "101.7"), says="(a) (1 + 2 cos α)/3. (b) See the table; k = 1. (c) 0.153 and 0.097. (d) 25. (e) 102, about four times. (f) The wave of even and odd never dies.")
    # 20 the ship in the fog
    names = [1.8, 2.2, 3.6, 4.4, 5.4, 6.6, 7.2, 8.8, 9.0, 11.0, 14.4, 22.0]
    whole = lambda v, w: abs(v / w - round(v / w)) < 1e-9  # noqa: E731
    a(20, all(whole(v, 2.2) or whole(v, 1.8) for v in names) and close(11 / 2.2, 5) and close(2.2 * 60, 132) and close(7.2 / 1.8, 4) and close(1.8 * 60, 108) and close(1 / (2.2 - 1.8), 2.5) and close(1 / (7.3 - 7.2), 10, rel=1e-9), says="(a) The hiss has the mean zero, loud or not. (b) Square it. (c) Five blades, 132 turns a minute; the blades are not quite alike. (d) A second ship, four blades, 108 turns a minute. (e) 2.5 s; 10 s.")
    # 21 the flag on the Moon
    moon, light = 3.844e8, 550e-9
    a(21, rounds_to(light / 2.4 * 1e7, "2.3") and rounds_to(light / 2.4 * moon, "88") and rounds_to(light * moon / 1.5, "141") and rounds_to(light / 0.2 * 50000, "0.14") and rounds_to(math.radians(42e-6 / 3600) * 1e10, "2.0") and close(0.0013 / 1e-10, 13e6) and rounds_to(deg(light / 0.003) * 60, "0.63"), says="(a) A spot of the shape sinc; at λ/D. (b) 2.3 · 10⁻⁷, 88 metres. (c) 141 metres. (d) It was only about 50 km away. (e) About as large as the Earth; pairs of telescopes each measure one wave.")
    # 22 why music is small
    bits = 2 * (20 * 8 + 100 * 3)
    a(22, rounds_to(1024 / 44.1, "23") and rounds_to(44100 / 1024, "43") and bits == 920 and rounds_to(1024 * 16 / bits, "18") and rounds_to(math.log2(1000 / 4), "8") and rounds_to(128 / 44.1, "2.9") and rounds_to(44100 / 128, "345"), says="(a) 23 ms; 43 Hz. (b) 920 bits, 18 times smaller. (c) log₂(1,000/4) = 8. (d) Only the transform sorts; not with noise. (e) Over the whole piece, also before the hit; short pieces.")
    # 23 the tower
    a(23, rounds_to(100 * (1 - (0.188 / 0.2) ** 2), "12") and rounds_to(1 / 0.012, "83") and rounds_to(abs(_rest(0.2, 1 / 3)), "0.133") and rounds_to(abs(_rest(0.188, 1 / 3)), "0.145") and rounds_to(1 / (pi * 0.004) / 10, "8.0") and rounds_to(1 / (pi * 0.010), "32"), says='(a) 12 per cent. (b) 83 seconds. (c) 0.133 and 0.145; "stiffer", which is wrong. (d) For example 10 times a second. (e) 80 and 32 seconds; something rubs. (f) Compare with the values of a year before.')
    # 24 Poisson's formula
    total = lambda b, power=1: sum(1 / (k * k + b * b) ** power for k in range(1, 200001)) + (1 / 200000.5 if power == 1 else 0)  # noqa: E731
    rule = lambda b: (pi * b / math.tanh(pi * b) - 1) / (2 * b * b)  # noqa: E731
    a(24, close(total(0.5), rule(0.5), rel=1e-9) and close(1 + 2 * sum(exp(-0.7 * n) for n in range(1, 200)), 1 / math.tanh(0.35), rel=1e-9) and rounds_to(sum(1 / (k * k + 0.25) for k in range(1, 6)) + 1 / 5.5, "1.4264") and rounds_to(rule(0.5), "1.4254") and close(rule(0.01), pi**2 / 6 - 1e-4 * pi**4 / 90, rel=1e-7) and close(total(0, 2), pi**4 / 90, rel=1e-9) and rounds_to((1 / math.tanh(3 * pi) - 1) * 1e8, "1.3"), says="(a) coth(a/2). (b) See above. (c) 1.4264 against 1.4254. (d) π²/6 and π⁴/90. (e) 1.3 · 10⁻⁸ of the value; the transform at the whole numbers is the error.")


# ----- 17 paper lab -----


def _two_digits(a, r1, r2):
    """Cooley and Tukey's two steps (6) and (7) for N = r1 r2: the list in between and the values."""
    n = r1 * r2
    w = lambda e: cmath.exp(2j * math.pi * (e % n) / n)  # noqa: E731
    middle = [[sum(a[k1 * r2 + k0] * w(j0 * k1 * r2) for k1 in range(r1)) for k0 in range(r2)] for j0 in range(r1)]
    return middle, [sum(middle[j % r1][k0] * w(j * k0) for k0 in range(r2)) for j in range(n)]


def _in_place(a):
    """Their method with r = 2, equation (20): all lists on the way, and the values in the right order."""
    a, n = [complex(v) for v in a], len(a)
    m = n.bit_length() - 1
    back = lambda k, b: int(format(k, f"0{b}b")[::-1], 2) if b else 0  # noqa: E731
    steps = []
    for step in range(1, m + 1):
        apart = n >> step
        for k in range(n):
            if not k & apart:
                turn = cmath.exp(2j * math.pi * back(k // (2 * apart), step - 1) * apart / n)
                a[k], a[k + apart] = a[k] + turn * a[k + apart], a[k] - turn * a[k + apart]
        steps.append(list(a))
    return steps, [a[back(j, m)] for j in range(n)]


def _real_turns(m, points):
    """Multiplications by a turn that is not 1, i, -1, -i, for sides with 2^m points in a box of `points`."""
    return sum(points / 2 * (1 - 2.0 ** (2 - step)) for step in range(3, m + 1))


def _tail(x):
    """The share of the bell curve beyond x standard deviations, on one side."""
    return math.erfc(x / math.sqrt(2)) / 2


@page(S + "paper-lab/")
def _(a):
    root, ln, exp, pi, lb = math.sqrt, math.log, math.exp, math.pi, math.log2
    turned = lambda x: [v.conjugate() for v in _dft([complex(u).conjugate() for u in x])]  # noqa: E731

    # 1 N = 4, there and back
    x = turned([3, 1, 0, 2])
    y = [v / 4 for v in turned(x)]
    a(1, _near(x, [6, 3 - 1j, 0, 3 + 1j]) and _near(y, [3, 2, 0, 1]) and _near([y[-k] for k in range(4)], [3, 1, 0, 2]) and close(sum(abs(v) ** 2 for v in x), 56), says='(a) W = i, and X = 6, 3 − i, 0, 3 + i; (b) none, so an "operation" is a tally stroke and no measure of time; (c) 3, 2, 0, 1, and one has to read it backwards from the second place on; (d) because a turn by −k steps is a turn by N − k steps')
    # 2 the missing step, and the count
    a(2, all(((j1 * 25 + j0) * k1 * 40 - j0 * k1 * 40) % 1000 == 0 for j1 in range(40) for j0 in range(25) for k1 in range(25)) and 1000 * (25 + 40) == 65000 and close(1e6 / 65000, 15.4, abs_=0.05), says="(a) the first part of the exponent is j₁k₁N, a number of whole turns; (b) the inner sum needs only the last digit of j, so it is done once and used r₂ times; (c) N numbers with r₁ operations each, then N numbers with r₂ operations each; (d) 65,000 against 1,000,000, about 15 times less")
    # 3 six numbers
    middle, x = _two_digits([1, 2, 3, 3, 2, 1], 2, 3)
    a(3, _near(middle[0] + middle[1], [4, 4, 4, -2, 0, 2]) and _near(x, [12, -3 + root(3) * 1j, 0, 0, 0, -3 - root(3) * 1j]) and _near(x, turned([1, 2, 3, 3, 2, 1])) and close(sum(abs(v) ** 2 for v in x), 168) and 6 * 5 == 30, says="(a) W³ = −1; A₁ = 4, 4, 4 and −2, 0, 2; (b) X = 12, −3 + 1.732i, 0, 0, 0, −3 − 1.732i, the even j take the sums and the odd j the differences; (c) the three sums are equal, so the waves 2 and 4 are absent; (d) 30 against 36")
    # 4 splitting
    a(4, all((s + t < s * t) or (s, t) == (2, 2) for s in range(2, 60) for t in range(2, 60)) and [1024 * v for v in (1024, 64, 20, 20)] == [1048576, 65536, 20480, 20480], says="(a) (s − 1)(t − 1) ≥ 1 gives s + t ≤ st, and equality only for s = t = 2; (b) split down to the primes, and for a prime N there is no gain; (c) 1,048,576, then 65,536, 20,480 and 20,480; (d) it is right: half of the counted multiplications are by 1")
    # 5 the table with one wrong digit
    printed = {2: 2.00, 3: 1.88, 4: 2.00, 5: 2.15, 6: 2.31, 7: 2.49, 8: 2.67, 9: 2.82, 10: 3.01}
    wrong = {r for r, v in printed.items() if abs(r / lb(r) - v) > 0.0051}
    three = {3: 1.595, 6: 1 + 1.595, 9: 2 * 1.595}
    limits = [(3 / 1.885, 3 / 1.875), (6 / 2.315 - 1, 6 / 2.305 - 1), (4.5 / 2.825, 4.5 / 2.815)]
    a(5, wrong == {3, 6, 9} and all(rounds_to(r / v, f"{printed[r]:.2f}") for r, v in three.items()) and all(lo < 1.595 < hi and not lo < lb(3) < hi for lo, hi in limits) and rounds_to(100 * (1 - 3 / lb(3) / 2), "5.4") and rounds_to(100 * (10 / lb(10) / 2 - 1), "50.5") and rounds_to(math.e / lb(math.e), "1.884"), says="(a) 1.88, 2.31 and 2.82 should be 1.89, 2.32 and 2.84; (b) all three need log₂ 3, and with 1.595 in place of 1.585 the printed values come out; (c) 5.4 % fewer operations, and the 50 % are 50.5 %; (d) no, they chose r = 2 for other reasons; (e) r = e, with the ratio 1.884")
    # 6 eight numbers in place
    steps, x = _in_place([4, 2, 1, 0, 0, 0, 1, 2])
    r8 = root(8)
    shown = _near(steps[1], [6, 4, 2, 0, 4, 2 - 2j, 4, 2 + 2j]) and _near(x, [4 + 4 * math.cos(pi * j / 4) + 2 * math.cos(pi * j / 2) for j in range(8)])
    steps, x = _in_place(range(8))
    a(6, shown and _near(steps[0], [4, 6, 8, 10, -4, -4, -4, -4]) and _near(steps[1], [12, 16, -4, -4, -4 - 4j, -4 - 4j, -4 + 4j, -4 + 4j]) and _near(x, turned(range(8))) and close(x[1].imag, -4 - 2 * r8, abs_=1e-9) and rounds_to(x[1].imag, "-9.66") and rounds_to(x[3].imag, "-1.66") and int("0011"[::-1], 2) == 12, says="(a) see the table; (b) 28, −4 − 9.66i, −4 − 4i, −4 − 1.66i, −4, −4 + 1.66i, −4 + 4i, −4 + 9.66i; (c) they are mirror images, in the places 4 and 7; (d) X(0) is the sum of all A, and the mean of all X is A(0); (e) in place 12, and in place 6")
    # 7 the store of 1965
    a(7, 2 * 2**13 == 32768 / 2 and 2 * 2**14 == 32768 and 2 * 2 * 2**12 == 16384 and [int(format(k, "03b")[::-1], 2) for k in range(8)] == [0, 4, 2, 6, 1, 5, 3, 7], says="(a) half of the store, and all of it; (b) 4,096 numbers; (c) a list of 2¹⁴ would leave no room for the program; (d) yes, by swapping pairs")
    # 8 the clock of 1965
    t = 2 * 2**13 * 13
    one = 0.13 * 60 / t
    a(8, t == 212992 and rounds_to(1e6 * one, "37") and rounds_to(4**13 * one / 60, "41") and rounds_to(4**13 / t, "315") and close(3 * _real_turns(4, 4096) / 4096, 1.875) and close(_real_turns(12, 4096) / 4096, 4.5, abs_=0.001) and rounds_to(0.065 / 0.045, "1.4") and rounds_to(0.075 / 0.035, "2.1"), says="(a) 212,992, for a list and for a box; (b) 37 millionths of a second; (c) 41 minutes, 315 times as long; (d) most turns in short transforms are 1, i, −1, −i: 1.875 N real multiplications against 4.5 N; (e) between 1.4 and 2.1")
    # 9 four rooms in a ring
    b = [v / 4 for v in _dft([30, 0, 0, 0])]
    low = [(3 - 2 * math.cos(pi * k / 2)) for k in range(4)]
    waves = [p / q for p, q in zip(b, low)]
    x = turned(waves)
    a(9, _near(b, [7.5] * 4) and _near(low, [1, 3, 5, 3]) and _near(waves, [7.5, 2.5, 1.5, 2.5]) and _near(x, [14, 6, 4, 6]) and _near([3 * x[j] - x[(j + 1) % 4] - x[j - 1] for j in range(4)], [30, 0, 0, 0]) and close(2 - 2 * math.cos(0), 0), says="(a) one unit for each neighbour and one for the outside; a = c = −1, b = 3; (b) 7.5 each; (c) 1, 3, 5, 3; A = 7.5, 2.5, 1.5, 2.5; X = 14, 6, 4, 6; (d) 42 − 12 = 30, and all four together give 30 units to the outside; (e) that the list closes to a ring, which is wrong for a row; (f) division by 0 for k = 0: without a loss the hut warms up for ever")
    # 10 a signal is a point
    f, g = (3, 1, -1, 1), (2, 1, 0, -1)
    axes = [(0.5,) * 4, (1 / root(2), 0, -1 / root(2), 0), (0, 1 / root(2), 0, -1 / root(2)), (0.5, -0.5, 0.5, -0.5)]
    dot = lambda p, q: sum(u * v for u, v in zip(p, q))  # noqa: E731
    fn, gn = [dot(f, u) for u in axes], [dot(g, u) for u in axes]
    kept = [sum(gn[i] * axes[i][k] for i in range(3)) for k in range(4)]
    a(10, all(close(dot(axes[i], axes[j]), float(i == j), abs_=1e-12) for i in range(4) for j in range(4)) and rounds_to(root(dot(f, f)), "3.46") and close(dot(f, f) / 4, 3) and rounds_to(math.dist(f, g), "2.45") and close(math.dist(fn, gn), math.dist(f, g)) and _near(fn, [2, r8, 0, 0]) and _near(gn, [1, root(2), root(2), 1]) and _near(kept, [1.5, 1.5, -0.5, -0.5]) and rounds_to(math.dist(fn[:3], gn[:3]), "2.24"), says="(a) 3.46; E = 3, P = 3; (b) 2.45; (c) the constant, one cosine, one sine, and the fastest wave; (d) f = (2, 2.83, 0, 0) and g = (1, 1.41, 1.41, 1), length and distance stay as they were; (e) g becomes 1.5, 1.5, −0.5, −0.5, the distance falls to 2.24, and a filter that only removes or weakens waves never moves signals apart")
    # 11 the song
    n = 2 * 180 * 20000
    a(11, n == 7200000 and rounds_to(n**2 / 1e9 / 3600, "14") and rounds_to(2 * n * lb(n) / 1e9, "0.33") and rounds_to(n / (2 * lb(n)) / 1000, "158"), says="(a) 7.2 million; (b) 14 hours against a third of a second; (c) he only needs that lengths and distances do not change")
    # 12 two numbers in one
    mixed = lambda p, q: "".join(u + v for u, v in zip(p, q))  # noqa: E731
    a(12, mixed("3141", "2718") == "32174118" and "33000000"[::2] == "3000" and "32999999"[::2] == "3999" and mixed("1999", "3000").startswith("139090") and mixed("2000", "3000").startswith("23000") and close(1 / 0.02, 50), says="(a) .32174118, take the digits in turn; (b) .3000 instead of .3999; (c) .2 is also .1999… and .3 is also .2999…, so the point has four z; (d) 50 strands, L ≈ 50, and the message is known 50 times more exactly; (e) now and then a wrong strand is taken, and the error jumps")
    # 13 balls of skin
    a(13, _all([(100 * (1 - 0.99**2), "2"), (100 * (1 - 0.99**3), "3"), (100 * (1 - 0.99**100), "63"), (100 * (1 - 0.99**1000), "99.996"), (100 * (1 - 0.5**0.001), "0.07")]), says="(a) 2 %, 3 %, 63 %, 99.996 %; (b) 0.07 % of the radius; (c) nearly exactly r; (d) in three dimensions the skin holds only 3 %, the effect comes with n")
    # 14 the noise has a length
    fourth = _area(lambda v: v**4 * exp(-v * v / 2), -12, 12, 4000) / root(2 * pi)
    a(14, close(fourth - 1, 2, rel=1e-6) and _all([(100 / root(40), "16"), (100 / root(12000), "0.9"), (100 / root(2 * n), "0.026")]), says="(a) nN and N√(2n); (b) 1/√(2n); (c) 16 %, 0.9 %, 0.026 %; (d) a sharp skin with the radius √(nN)")
    # 15 the printed formula, with TW = 3 and N = 2
    tw, noise = 3, 2.0
    given = lambda v: exp(-v * v / (2 * tw * noise)) / root(2 * pi * 2 * tw * noise)  # noqa: E731
    total = _area(given, -60, 60, 6000)
    a(15, close(total, 1 / root(2), rel=1e-6) and close(_area(lambda v: v * v * given(v), -60, 60, 6000) / total, tw * noise, rel=1e-6) and rounds_to(total, "0.71") and close(_area(lambda v: exp(-v * v / (2 * noise)) / root(2 * pi * noise), -60, 60, 6000), 1, rel=1e-6), says="(a) $$(2\\pi N)^{-TW}\\exp\\!\\left(-\\tfrac{1}{2N}\\sum x_n^2\\right)$$ for all values together; (b) the units pass, the total is 0.71 instead of 1, the mean square is TWN instead of N; (c) no, N is missing in the second exponent, and there the units notice it; (d) yes, only the sum of the squares matters")
    # 16 the telephone
    c = 3000 * lb(1001)
    a(16, rounds_to(c / 100, "299") and rounds_to(3000 * lb(2001) / 100, "329") and rounds_to(6000 * lb(501) / 100, "538") and rounds_to(100 * (lb(2001) / lb(1001) - 1), "10") and rounds_to(100 * (2 * lb(501) / lb(1001) - 1), "80") and 1 - pi / root(12) > 0.09, says="(a) M is at most $$\\left(\\tfrac{P+N}{N}\\right)^{TW}$$ for the time T; (b) C = W log₂((P + N)/N), and T cancels; (c) 29,900 per second; (d) twice the power brings 10 %, twice the band 80 %; (e) yes, it remains to be shown that so many signals can be placed")
    # 17 eight decibels
    far = 4.265
    db = lambda v: 10 * math.log10(v)  # noqa: E731
    square = lambda b: sum((2 * k - b + 1) ** 2 for k in range(b)) / b  # noqa: E731
    a(17, close(_tail(far), 1e-5, rel=0.01) and close(2 * _tail(4.42), 1e-5, rel=0.02) and rounds_to(far**2, "18.2") and all(close(square(b), (b * b - 1) / 3) for b in range(2, 12)) and all(rounds_to(db(far**2 * square(b)) - db(b * b - 1), "7.8") for b in (2, 3, 4, 5, 7, 10)) and rounds_to(far**2 / 3, "6.06") and rounds_to(db(4.42**2 / 3), "8.1") and rounds_to(root(far**2 / 3), "2.5"), says="(a) 8.53√N; (b) 18.2, two digits, 3, and 7.8 dB; (c) P/N = 6.06(b² − 1) against b² − 1, so the gap never changes; (d) it grows to about 8.1 dB; (e) a sixth of the energy, or 2.5 times the distance")
    # 18 the lens
    p, q = 3.0, 1.0
    h = root(p * q / (p + q))
    a(18, rounds_to(math.degrees(1 / root(6000)), "0.7") and close(root(p) * root(q) / 2, root(p + q) * h / 2) and close((h / root(p)) ** 2, q / (p + q)) and close(h, root(p) / 2), says="(a) the cosine is about 1/√n, which is 0.7° for n = 6,000; (b) h = √(PN/(P + N)), times √(2TW); (c) the ratio of the balls to the power 2TW; (d) below $$M\\left(\\tfrac{N}{P+N}\\right)^{TW}$$ in all, which allows $$M=\\varepsilon\\left(\\tfrac{P+N}{N}\\right)^{TW}$$ points, the bound (21) except for ε; (e) if the mean is below ε, one code must be, but he does not say which")
    # 19 the price of a code by lot
    c, need = 3000 * lb(4), lb(1e6)
    a(19, close(c, 6000) and rounds_to(1000 * need / 600, "33") and rounds_to(5400 * need / 600, "179") and rounds_to(need / 60, "0.33") and rounds_to(5940 * need / 60, "1973") and close(100 * 0.01 / 2, 0.5), says="(a) 6,000; (b) 33 ms by the bound, really about ten times as long, because the noise scatters; (c) 2¹⁷⁹; (d) 0.33 s and 2¹⁹⁷³ by the bound, really much longer; (e) 0.5 %")
    # 20 the price of one digit
    power, hiss = 1e-16, 4e-21
    wide = power / hiss
    a(20, close(wide, 25000) and rounds_to(wide / ln(2) / 100, "361") and rounds_to(1e21 * power / wide, "4.0") and rounds_to(1e21 * hiss * ln(2), "2.8") and all(power / (w * lb(1 + wide / w)) > hiss * ln(2) for w in (1e3, 1e4, 1e5, 1e6, 1e7)) and rounds_to(20000 * ln(2) / wide, "0.55") and rounds_to(500 * lb(1.2) * ln(2), "91"), says="(a) 25,000 Hz; 25,000 and 36,100 per second; (b) 4.0 · 10⁻²¹ and 2.8 · 10⁻²¹ J; (c) ln(1 + x) < x, and W cancels; (d) 0.55 s, with a wide band")
    # 21 water in four bands
    floor = (1, 2, 4, 9)
    best = sum(lb(5 / v) for v in floor[:3])
    even = lambda noise: sum(lb(1 + 2 / v) for v in noise)  # noqa: E731
    others = [(u, v, w, 16 - u - v - w) for u in range(1, 14) for v in range(1, 14) for w in range(1, 14) if 16 - u - v - w > 0]
    a(21, close((8 + 7) / 3, 5) and rounds_to(best, "3.97") and rounds_to(even(floor), "3.46") and rounds_to(even((4,) * 4), "2.34") and all(even(o) >= even((4,) * 4) - 1e-12 for o in others), says="(a) level 5, the fourth band stays dry, shares 4, 3, 1, 0; (b) 3.97 against 3.46; (c) the same extra power brings most where the sum is smallest; (d) 2.34, and equal shares already give at least this against any noise with the total 16")
    # 22 the telephone wire, Shannon's part
    a(22, 256 * 4312.5 == 1104000 and rounds_to(lb(1001), "9.97") and int(lb(1 + 1000 / 6)) == 7 and rounds_to(6 * (2**15 - 1) / 1000, "197") and rounds_to(db(6 * (2**15 - 1)), "53") and rounds_to((100 * 10 + 80 * 6 + 50 * 2) * 4000 / 1e6, "6.3"), says="(a) 1,104,000 Hz; (b) 9.97; (c) 7; (d) about 197,000, or 53 dB; (e) 6.3 million digits a second")
    # 23 the telephone wire, the arithmetic
    a(23, 2 * 1104000 / 4000 == 552 and 68 * 552 == 69 * 544 and rounds_to(512**2 * 4000 / 1e6, "1049") and rounds_to(2 * 512 * 9 * 4000 / 1e6, "37") and 1104000 / 8 == 138000, says="(a) 2,208,000 a second, 552 a round; (b) as a guard against the echo; (c) 1,049 million against 37 million; (d) only the fast way fits into the device; (e) each band must be so narrow that noise and damping are even in it")
    # 24 the radio station
    a(24, round(900000 / 4312.5) == 209 and 10 * 4000 == 40000 and 40000 / 6.3e6 < 0.01 and rounds_to(209 * 4312.5 / 100, "9013") and 208 * 4312.5 == 897000, says="(a) 209; (b) no power for this band, 40,000 digits a second lost; (c) leakage, since the station has no whole number of turns in the block; (d) the band is full of errors, so one has to measure again and shift the digits")
    # 25 two kinds of bounds: fewer operations are possible, more digits are not
    a(25, all(_real_turns(m, 2**m) < 2 * m * 2**m for m in range(1, 20)) and best > even(floor), says="(a) for the first a better method, for the second an error in the proof or other assumptions; (b) the first; (c) Cooley and Tukey give the recipe, Shannon only the proof that there is one")
